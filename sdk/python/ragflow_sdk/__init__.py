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
RAGFlow Python SDK 包入口。

提供对 RAGFlow 服务的 Python 客户端封装，包括：
- RAGFlow: 主客户端，负责 API 认证与数据集/对话/检索/Agent 等高层操作
- DataSet: 知识库（数据集）管理
- Chat: 基于知识库的对话助手管理
- Session: 对话会话，支持 Chat 与 Agent 两种会话类型
- Document: 文档管理（上传、解析、分块）
- Chunk: 文档分块（检索单元）的增删改查
- Agent: Agent 工作流的管理与会话
"""

from beartype.claw import beartype_this_package
beartype_this_package()

import importlib.metadata

from .ragflow import RAGFlow
from .modules.dataset import DataSet
from .modules.chat import Chat
from .modules.session import Session
from .modules.document import Document
from .modules.chunk import Chunk
from .modules.agent import Agent

# 从包元数据读取版本号
__version__ = importlib.metadata.version("ragflow_sdk")

# 对外导出的公共 API
__all__ = [
    "RAGFlow",
    "DataSet",
    "Chat",
    "Session",
    "Document",
    "Chunk",
    "Agent"
]
