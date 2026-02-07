---
sidebar_position: 25
slug: /execute_sql
---

# 执行 SQL 工具

在指定关系型数据库上执行 SQL 查询的工具。

---

**执行 SQL** 工具用于连接关系型数据库并运行 SQL 查询，查询可直接输入或由**智能体**组件的 Text2SQL 能力生成。

## 前置条件

- 已正确配置并运行的数据库实例。
- 数据库类型须为：MySQL、PostgreSQL、MariaDB、Microsoft SQL Server 之一。

## 示例

可将**智能体**组件与**执行 SQL** 工具配合：智能体生成 SQL，**执行 SQL** 负责连接与执行。**SQL 助手**智能体模板即为此类配置示例。

## 配置项

### SQL statement（SQL 语句）

在此文本框中可编写静态 SQL（如 `SELECT * FROM my_table`）或使用变量的动态 SQL。点击 **(x)** 或输入 `/` 可插入变量。若与智能体配合由智能体生成 SQL，可将该智能体的 `content` 输出插入此字段。

### Database type（数据库类型）

当前支持：MySQL、PostgreSQL、MariaDB、Microsoft SQL Server (Mssql)。

### Database（数据库）

连接信息（主机、端口、库名、用户名、密码等）。详见组件面板。
