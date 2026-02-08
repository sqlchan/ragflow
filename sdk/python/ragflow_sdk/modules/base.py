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
SDK 资源基类模块。

Base 是所有 API 资源对象（DataSet、Chat、Session、Document、Chunk、Agent 等）的基类，
负责：从服务端返回的字典填充属性、递归嵌套 Base 子对象、序列化为 JSON、以及委托 RAGFlow 客户端发起 HTTP 请求。
"""


class Base:
    """API 资源基类：持有一个 RAGFlow 客户端引用，并从 res_dict 初始化/更新自身属性。"""

    def __init__(self, rag, res_dict):
        """
        rag: RAGFlow 客户端实例
        res_dict: 服务端返回的字典，用于填充当前对象属性（嵌套 dict 会转成 Base 子对象）
        """
        self.rag = rag
        self._update_from_dict(rag, res_dict)

    def _update_from_dict(self, rag, res_dict):
        """用 res_dict 更新当前对象属性；值为 dict 时递归构造为 Base 子对象。"""
        for k, v in res_dict.items():
            if isinstance(v, dict):
                self.__dict__[k] = Base(rag, v)
            else:
                self.__dict__[k] = v

    def to_json(self):
        """将当前对象序列化为可提交的 JSON 字典（排除私有属性和 rag 引用，Base 子对象递归 to_json）。"""
        pr = {}
        for name in dir(self):
            value = getattr(self, name)
            if not name.startswith("__") and not callable(value) and name != "rag":
                if isinstance(value, Base):
                    pr[name] = value.to_json()
                else:
                    pr[name] = value
        return pr

    def post(self, path, json=None, stream=False, files=None):
        """委托 RAGFlow 客户端发送 POST 请求。"""
        res = self.rag.post(path, json, stream=stream, files=files)
        return res

    def get(self, path, params=None):
        """委托 RAGFlow 客户端发送 GET 请求。"""
        res = self.rag.get(path, params)
        return res

    def rm(self, path, json):
        """委托 RAGFlow 客户端发送 DELETE 请求。"""
        res = self.rag.delete(path, json)
        return res

    def put(self, path, json):
        """委托 RAGFlow 客户端发送 PUT 请求。"""
        res = self.rag.put(path, json)
        return res

    def __str__(self):
        return str(self.to_json())
