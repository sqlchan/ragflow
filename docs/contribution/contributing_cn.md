---
sidebar_position: 1
slug: /contributing
---

# 贡献指南

面向 RAGFlow 社区贡献者的一般性指南。

---

本文档提供向 RAGFlow 提交贡献时的指南与主要注意事项。

- 报告 Bug：请通过 [GitHub issue](https://github.com/infiniflow/ragflow/issues/new/choose) 向我们提交。
- 其他问题：可在 [Discussions](https://github.com/orgs/infiniflow/discussions) 中查看已有讨论或发起新讨论。

## 您可以贡献什么

以下列举了部分可贡献内容，并非完整列表。

- 提出或实现新功能
- 修复 Bug
- 添加测试用例或示例
- 发布博客或教程
- 更新现有文档、代码或注释
- 建议更友好的错误码

## 提交拉取请求（PR）

### 一般流程

1. Fork 我们的 GitHub 仓库。
2. 将您的 Fork 克隆到本地：
   `git clone git@github.com:<yourname>/ragflow.git`
3. 创建本地分支：
   `git checkout -b my-branch`
4. 在提交信息中提供充分说明
   `git commit -m '在提交信息中提供充分说明'`
5. 将更改提交到本地分支并推送到 GitHub：（包含必要的提交信息）
   `git push origin my-branch.`
6. 提交拉取请求以供审核。

### 提交 PR 前

- 考虑将大型 PR 拆分为多个较小、独立的 PR，以保持可追溯的开发历史。
- 确保您的 PR 只解决一个问题，或将无关更改控制在较小范围。
- 贡献新功能时请添加测试用例。它们能证明代码正确运行，并防范未来改动带来的潜在问题。

### 描述您的 PR

- 确保 PR 标题简洁清晰，提供所需全部信息。
- 如适用，在 PR 描述中引用对应的 GitHub issue。
- 对*破坏性变更*或*API 变更*，在描述中包含足够的设计细节。

### 审核与合并 PR

合并前请确保您的 PR 通过所有持续集成（CI）测试。
