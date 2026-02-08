#
#  Copyright 2025 The InfiniFlow Authors. All Rights Reserved.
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
Chunk（文档分块）模块。

封装文档分块资源：表示知识库中的最小检索单元，包含正文、关键词、问句等；
支持更新分块内容；检索接口返回的也是 Chunk 列表（带相似度等字段）。
"""

from .base import Base


class ChunkUpdateError(Exception):
    """分块更新失败时抛出的异常，可携带 code、message、details。"""

    def __init__(self, code=None, message=None, details=None):
        self.code = code
        self.message = message
        self.details = details
        super().__init__(message)


class Chunk(Base):
    """文档分块资源：属于某文档下的一个检索单元，可更新 content/keywords/questions 等。"""

    def __init__(self, rag, res_dict):
        self.id = ""
        self.content = ""
        self.important_keywords = []
        self.questions = []
        self.create_time = ""
        self.create_timestamp = 0.0
        self.dataset_id = None
        self.document_name = ""
        self.documnet_keyword = ""
        self.document_id = ""
        self.available = True
        # 检索结果中的附加字段：相似度、向量/词项相似度、位置、文档类型
        self.similarity = 0.0
        self.vector_similarity = 0.0
        self.term_similarity = 0.0
        self.positions = []
        self.doc_type = ""
        # 仅保留与当前类已有属性对应的键，避免 Base 注入未知字段
        for k in list(res_dict.keys()):
            if k not in self.__dict__:
                res_dict.pop(k)
        super().__init__(rag, res_dict)

        # 兼容旧字段名：无 document_name 时用 documnet_keyword
        if not self.document_name:
            self.document_name = self.documnet_keyword

    def update(self, update_message: dict):
        """更新当前分块（如 content、important_keywords、questions），失败时抛出 ChunkUpdateError。"""
        res = self.put(f"/datasets/{self.dataset_id}/documents/{self.document_id}/chunks/{self.id}", update_message)
        res = res.json()
        if res.get("code") != 0:
            raise ChunkUpdateError(
                code=res.get("code"),
                message=res.get("message"),
                details=res.get("details")
            )