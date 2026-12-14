# Neo4j 导入说明（D05 V0.1）

## 环境事实（2026-12-15）
- 本机已用官方 **Neo4j Community 5.26.1** unix tarball + Temurin JDK 21 完成导入与核对查询（**未使用 Docker**）。
- 可执行脚本：`import_load_csv.cypher`（新建）。
- 原模板 `import.cypher` **保留**（约束与注释示例）。
- 核对报告：`../07_validation/neo4j_import_query_report.md`。

## 建议步骤（复现）
1. 安装 JDK 17/21 与 Neo4j Community，创建空库。
2. 将 `nodes/` 与 `relationships/` 下 CSV 放入 Neo4j `import` 目录。
3. 先执行 `import.cypher` 中的约束，或直接运行 `import_load_csv.cypher`（内含约束 + LOAD CSV）。
4. 运行 `../07_validation/neo4j_verification_queries.cypher`，对照报告中的期望计数。

## 状态边界
- 本机验证成功 ≠ approved。已通过 Pull Request 提交到仓库，尚未合并进 main。
