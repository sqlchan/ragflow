#
#  Copyright 2024 The InfiniFlow Authors. All Rights Reserved.
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.
#
"""
深度研究（Deep Research）模块：基于 LLM 的多步推理与多源检索的问答流程。
通过“思考 → 提取搜索词 → 检索（知识库/网页/知识图谱）→ 抽取相关信息 → 继续思考”的循环，
直到得到答案或达到最大搜索次数。
"""
import logging
import re
from functools import partial
from agentic_reasoning.prompts import BEGIN_SEARCH_QUERY, BEGIN_SEARCH_RESULT, END_SEARCH_RESULT, MAX_SEARCH_LIMIT, \
    END_SEARCH_QUERY, REASON_PROMPT, RELEVANT_EXTRACTION_PROMPT
from api.db.services.llm_service import LLMBundle
from rag.nlp import extract_between
from rag.prompts import kb_prompt
from rag.utils.tavily_conn import Tavily


class DeepResearcher:
    """
    深度研究代理：对用户问题进行多轮“推理 + 检索”，融合知识库、网页（Tavily）与知识图谱结果后给出答案。
    """

    def __init__(self,
                 chat_mdl: LLMBundle,
                 prompt_config: dict,
                 kb_retrieve: partial = None,
                 kg_retrieve: partial = None
                 ):
        self.chat_mdl = chat_mdl          # 对话/推理用大模型
        self.prompt_config = prompt_config  # 配置（含 tavily_api_key、use_kg 等）
        self._kb_retrieve = kb_retrieve   # 知识库检索函数 partial(question=...)
        self._kg_retrieve = kg_retrieve   # 知识图谱检索函数 partial(question=...)

    @staticmethod
    def _remove_tags(text: str, start_tag: str, end_tag: str) -> str:
        """通用标记移除：删除文本中介于 start_tag 与 end_tag 之间的内容（含标记本身）。"""
        pattern = re.escape(start_tag) + r"(.*?)" + re.escape(end_tag)
        return re.sub(pattern, "", text)

    @staticmethod
    def _remove_query_tags(text: str) -> str:
        """移除搜索查询标记及其之间的内容，用于界面展示时隐藏原始查询格式。"""
        return DeepResearcher._remove_tags(text, BEGIN_SEARCH_QUERY, END_SEARCH_QUERY)

    @staticmethod
    def _remove_result_tags(text: str) -> str:
        """移除搜索结果标记及其之间的内容，用于界面展示时隐藏原始结果格式。"""
        return DeepResearcher._remove_tags(text, BEGIN_SEARCH_RESULT, END_SEARCH_RESULT)

    async def _generate_reasoning(self, msg_history):
        """根据当前对话历史流式生成下一步推理内容（模型可能在其中写入搜索查询）。"""
        query_think = ""
        if msg_history[-1]["role"] != "user":
            msg_history.append({"role": "user", "content": "Continues reasoning with the new information.\n"})
        else:
            msg_history[-1]["content"] += "\n\nContinues reasoning with the new information.\n"
            
        async for ans in self.chat_mdl.async_chat_streamly(REASON_PROMPT, msg_history, {"temperature": 0.7}):
            ans = re.sub(r"^.*</think>", "", ans, flags=re.DOTALL)
            if not ans:
                continue
            query_think = ans
            yield query_think
            query_think = ""
        yield query_think

    def _extract_search_queries(self, query_think, question, step_index):
        """从模型推理文本中解析出位于搜索查询标记之间的所有查询；第一步若未解析到则用原问题作为查询。"""
        queries = extract_between(query_think, BEGIN_SEARCH_QUERY, END_SEARCH_QUERY)
        if not queries and step_index == 0:
            # If this is the first step and no queries are found, use the original question as the query
            queries = [question]
        return queries

    def _truncate_previous_reasoning(self, all_reasoning_steps):
        """截断历史推理步，只保留首尾若干步及包含搜索标记的步，中间用 ... 省略，以控制上下文长度。"""
        truncated_prev_reasoning = ""
        for i, step in enumerate(all_reasoning_steps):
            truncated_prev_reasoning += f"Step {i + 1}: {step}\n\n"

        prev_steps = truncated_prev_reasoning.split('\n\n')
        if len(prev_steps) <= 5:
            truncated_prev_reasoning = '\n\n'.join(prev_steps)
        else:
            truncated_prev_reasoning = ''
            for i, step in enumerate(prev_steps):
                if i == 0 or i >= len(prev_steps) - 4 or BEGIN_SEARCH_QUERY in step or BEGIN_SEARCH_RESULT in step:
                    truncated_prev_reasoning += step + '\n\n'
                else:
                    if truncated_prev_reasoning[-len('\n\n...\n\n'):] != '\n\n...\n\n':
                        truncated_prev_reasoning += '...\n\n'
        
        return truncated_prev_reasoning.strip('\n')

    def _retrieve_information(self, search_query):
        """多源检索：依次执行知识库检索、网页检索（Tavily，若配置）、知识图谱检索（若开启），合并为 kbinfos。"""
        # 1. 知识库检索
        kbinfos = []
        try:
            kbinfos = self._kb_retrieve(question=search_query) if self._kb_retrieve else {"chunks": [], "doc_aggs": []}
        except Exception as e:
            logging.error(f"Knowledge base retrieval error: {e}")

        # 2. 网页检索（若配置了 Tavily API）
        try:
            if self.prompt_config.get("tavily_api_key"):
                tav = Tavily(self.prompt_config["tavily_api_key"])
                tav_res = tav.retrieve_chunks(search_query)
                kbinfos["chunks"].extend(tav_res["chunks"])
                kbinfos["doc_aggs"].extend(tav_res["doc_aggs"])
        except Exception as e:
            logging.error(f"Web retrieval error: {e}")

        # 3. 知识图谱检索（若配置启用）
        try:
            if self.prompt_config.get("use_kg") and self._kg_retrieve:
                ck = self._kg_retrieve(question=search_query)
                if ck["content_with_weight"]:
                    kbinfos["chunks"].insert(0, ck)
        except Exception as e:
            logging.error(f"Knowledge graph retrieval error: {e}")

        return kbinfos

    def _update_chunk_info(self, chunk_info, kbinfos):
        """将本次检索得到的 chunks 与 doc_aggs 合并进 chunk_info，用于最终引用与去重。"""
        if not chunk_info["chunks"]:
            # 首次检索：直接使用本次检索结果
            for k in chunk_info.keys():
                chunk_info[k] = kbinfos[k]
        else:
            # 合并新检索结果，按 chunk_id / doc_id 去重
            cids = [c["chunk_id"] for c in chunk_info["chunks"]]
            for c in kbinfos["chunks"]:
                if c["chunk_id"] not in cids:
                    chunk_info["chunks"].append(c)
                    
            dids = [d["doc_id"] for d in chunk_info["doc_aggs"]]
            for d in kbinfos["doc_aggs"]:
                if d["doc_id"] not in dids:
                    chunk_info["doc_aggs"].append(d)

    async def _extract_relevant_info(self, truncated_prev_reasoning, search_query, kbinfos):
        """根据当前搜索查询与截断后的历史推理，从检索结果中流式抽取并总结最相关的一条信息。"""
        summary_think = ""
        async for ans in self.chat_mdl.async_chat_streamly(
                RELEVANT_EXTRACTION_PROMPT.format(
                    prev_reasoning=truncated_prev_reasoning,
                    search_query=search_query,
                    document="\n".join(kb_prompt(kbinfos, 4096))
                ),
                [{"role": "user",
                  "content": f'Now you should analyze each web page and find helpful information based on the current search query "{search_query}" and previous reasoning steps.'}],
                {"temperature": 0.7}):
            ans = re.sub(r"^.*</think>", "", ans, flags=re.DOTALL)
            if not ans:
                continue
            summary_think = ans
            yield summary_think
            summary_think = ""
        
        yield summary_think

    async def thinking(self, chunk_info: dict, question: str):
        """
        深度研究主流程：多轮“推理 → 提取查询 → 检索 → 抽取相关信息”，
        通过异步生成器逐步 yield 思考内容与引用，供前端流式展示。
        """
        executed_search_queries = []  # 已执行过的搜索查询，避免重复检索
        msg_history = [{"role": "user", "content": f'Question:\"{question}\"\n'}]
        all_reasoning_steps = []  # 全部推理步，用于截断与续写
        think = "<think>"

        for step_index in range(MAX_SEARCH_LIMIT + 1):
            # 达到最大搜索次数时，注入“禁止继续搜索”的提示并结束
            if step_index == MAX_SEARCH_LIMIT - 1:
                summary_think = f"\n{BEGIN_SEARCH_RESULT}\nThe maximum search limit is exceeded. You are not allowed to search.\n{END_SEARCH_RESULT}\n"
                yield {"answer": think + summary_think + "</think>", "reference": {}, "audio_binary": None}
                all_reasoning_steps.append(summary_think)
                msg_history.append({"role": "assistant", "content": summary_think})
                break

            # 步骤 1：生成本步推理（可能包含搜索查询）
            query_think = ""
            async for ans in self._generate_reasoning(msg_history):
                query_think = ans
                yield {"answer": think + self._remove_query_tags(query_think) + "</think>", "reference": {}, "audio_binary": None}

            think += self._remove_query_tags(query_think)
            all_reasoning_steps.append(query_think)
            
            # 步骤 2：从推理中提取搜索查询
            queries = self._extract_search_queries(query_think, question, step_index)
            if not queries and step_index > 0:
                # 非首步且无查询时，视为推理结束，退出循环
                break

            # 对每个搜索查询依次执行检索与信息抽取
            for search_query in queries:
                logging.info(f"[THINK]Query: {step_index}. {search_query}")
                msg_history.append({"role": "assistant", "content": search_query})
                think += f"\n\n> {step_index + 1}. {search_query}\n\n"
                yield {"answer": think + "</think>", "reference": {}, "audio_binary": None}

                # 若该查询已执行过，直接复用“请参考先前结果”的提示，不再检索
                if search_query in executed_search_queries:
                    summary_think = f"\n{BEGIN_SEARCH_RESULT}\nYou have searched this query. Please refer to previous results.\n{END_SEARCH_RESULT}\n"
                    yield {"answer": think + summary_think + "</think>", "reference": {}, "audio_binary": None}
                    all_reasoning_steps.append(summary_think)
                    msg_history.append({"role": "user", "content": summary_think})
                    think += summary_think
                    continue
                
                executed_search_queries.append(search_query)
                
                # 步骤 3：截断历史推理，控制送入模型的上下文长度
                truncated_prev_reasoning = self._truncate_previous_reasoning(all_reasoning_steps)

                # 步骤 4：多源检索
                kbinfos = self._retrieve_information(search_query)

                # 步骤 5：合并检索结果到 chunk_info（引用与去重）
                self._update_chunk_info(chunk_info, kbinfos)

                # 步骤 6：从检索结果中抽取与当前查询最相关的信息
                think += "\n\n"
                summary_think = ""
                async for ans in self._extract_relevant_info(truncated_prev_reasoning, search_query, kbinfos):
                    summary_think = ans
                    yield {"answer": think + self._remove_result_tags(summary_think) + "</think>", "reference": {}, "audio_binary": None}

                all_reasoning_steps.append(summary_think)
                msg_history.append(
                    {"role": "user", "content": f"\n\n{BEGIN_SEARCH_RESULT}{summary_think}{END_SEARCH_RESULT}\n\n"})
                think += self._remove_result_tags(summary_think)
                logging.info(f"[THINK]Summary: {step_index}. {summary_think}")

        yield think + "</think>"
