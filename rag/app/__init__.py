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
# app 包：RAGFlow 文档解析与分块应用层
# 本包提供多种文档类型的解析与分块策略，每种策略对应一种“应用”类型（如书籍、论文、问答、表格等）。
# 各模块通过统一的 chunk() 接口对外提供“解析 + 分块 + tokenize”能力。