# D05 Neo4j 导入与查询验证报告

- 日期：2026-12-15（Asia/Shanghai）
- 包版本：D05 V0.1 / package 0.1.0
- 状态：draft（**非** approved）
- Neo4j：Community **5.26.1**（本机 tarball，非 Docker）
- JDK：Temurin 21.0.13.1+2
- 安装路径：`d05/neo4j-runtime/`（本地运行时，不作为对外交付物）
- 导入脚本：`package/06_neo4j/import_load_csv.cypher`（新建可执行脚本；原 `import.cypher` 模板保留）
- 连接：`bolt://127.0.0.1:7687`，用户 `neo4j`（仅本机验证）

## 1. 是否真正导入与查询

| 项 | 结果 |
|---|---|
| Neo4j 安装/启动 | 成功 |
| LOAD CSV 导入 | 成功（cypher-shell 退出码 0） |
| 核对查询 | 成功（见下文与 `neo4j_query_raw.txt`） |

## 2. 节点核对（期望 137）

| label | 实际 | 期望 |
|---|---|---|
| Scene | 9 | 9 |
| SubScene | 50 | 50 |
| GroutingMechanism | 6 | 6 |
| Parameter | 14 | 14 |
| ConstructionStage | 6 | 6 |
| SafetyBoundary | 12 | 12 |
| Rule | 39 | 39 |
| Evidence | 1 | 1 |
| **合计** | **137** | **137** |

## 3. 关系核对（期望 374）

| type | 实际 | 期望 |
|---|---|---|
| HAS_SUBSCENE | 50 | 50 |
| CANDIDATE_MECHANISM | 300 | 300 |
| ENFORCES | 15 | 15 |
| REQUIRES_PARAMETER | 9 | 9 |
| **合计** | **374** | **374** |

## 4. TBM-ANN 适用性边抽查

| mechanism | grade | condition_expression | knowledge_status |
|---|---|---|---|
| GM-PER | D | （空/NULL） | draft |
| GM-FRA | D | （空/NULL） | draft |
| GM-COM | C | （空/NULL） | draft |
| GM-JET | D | （空/NULL） | draft |
| GM-FIL | A | （空/NULL） | draft |
| GM-MIX | D | （空/NULL） | draft |

说明：CSV 中空字符串在 Neo4j 查询结果中显示为 NULL；与 D03「无附加条件」一致。

## 5. 18 个补行子类全 U

查询返回 18 行（全部六机理 grade 仅为 U）：

BUR-PRE, EXC-PRE, HDD-ADJ, LIN-EXT, LIN-FLOAT, LIN-VENT, PILE-EROS, PILE-FOUND, PILE-PIPE, PUL-ANN, SNK-ADJ, SNK-VOID, SUP-BACK, SUP-COMP, SUP-LEAK, TBM-LOSS, TBM-SEC, TBM-TAIL

## 6. approved 检查

- 适用性边 knowledge_status=approved：**0**
- 任意关系 approved：**0**
- 任意节点 approved / review_status=approved：**0**

## 7. SNK-WALL 条件

六条边的 `condition_expression` 均为 **「沉井未到位/仍需下沉」**；uncertainty 含「已到位另判 U」。grade：PER/FRA/COM/JET/MIX=C，FIL=D。

## 8. D03 PILE 六行与数据包一致性（复核）

| 子类 | D03 V0.3（PER…MIX） | 数据包 grade | 一致 |
|---|---|---|---|
| PILE-END | C*,C*,B*,D,B*,D | C*,C*,B*,D,B*,D | 是 |
| PILE-SIDE | C*,C*,B*,D,B*,D | C*,C*,B*,D,B*,D | 是 |
| PILE-ADJ | B,C,C,C,D,B | B,C,C,C,D,B | 是 |
| PILE-FOUND | U×6 | U×6 | 是 |
| PILE-PIPE | U×6 | U×6 | 是 |
| PILE-EROS | U×6 | U×6 | 是 |

## 9. 相关文件

- `neo4j_verification_queries.cypher` — 本次核对查询
- `neo4j_query_raw.txt` — cypher-shell 原始输出
- `neo4j_import_query_report.md` — 本报告
- `../06_neo4j/import_load_csv.cypher` — 可执行导入脚本
- `../06_neo4j/import.cypher` — 原模板（保留）

## 10. 开放问题

- 本机 Neo4j 为验证实例。已通过 Pull Request 提交到仓库，尚未合并进 main。
- 18 个 U 补行仍未定级；规范条文核验与 value_slot 数值填充仍待办。
- D06 未开始。
