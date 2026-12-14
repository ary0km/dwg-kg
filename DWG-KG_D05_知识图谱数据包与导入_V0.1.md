---
title: DWG-KG D05 知识图谱数据包与导入 V0.1
summary: 整理 Neo4j/LPG 导向结构化数据包，完成离线校验，并在本机 Neo4j Community 5.26.1 完成导入与查询核对。状态 draft，无 approved。已通过 Pull Request 提交到仓库，尚未合并进 main。
---

# DWG-KG D05：知识图谱数据包与导入 V0.1

> 项目：给排水管网工程土体注浆加固知识图谱（DWG-KG）  
> 文档编号：D05  
> 版本：V0.1  
> 日期：2026-12-15（Asia/Shanghai）  
> 状态：draft（**非** approved；**非**“已审核通过”）  
> 依据：交接文件 V0.6 §10 D05；D01 V0.1 未完成项 8；D02 V0.2；D03 V0.3；D04 V0.3  
> 源仓库 main 提交：`eb17c4b919f754cb6e03b004f264258341a20690`

---

## 0. 本版边界（必读）

1. **已完成：** 结构化数据包、JSON Schema、离线校验脚本与校验报告；Neo4j 导入模板与可执行 `import_load_csv.cypher`。
2. **本机已完成：** 本地 Neo4j Community 5.26.1 导入与核对查询（见 `d05/package/07_validation/neo4j_import_query_report.md`）。
3. **仍未完成：** 规范条文核验、18 个 U 补行定级、任何 `approved` 提升。已通过 Pull Request 提交到仓库，尚未合并进 main。
4. **不编造：** 规范条款号、通用注浆压力/孔距/方量数值。
5. **保留约束：** 九场景码、六机理码、十二条安全边界、适用性 A/B/C/D/N/U、证据 E1–E4、知识状态枚举。
6. **存储取向：** 场景/子类/机理/适用性关系优先 LPG（Neo4j）。本机已用官方 Community tarball（非 Docker）完成导入与查询验证；离线校验脚本仍保留可复现。

---

## 1. 交付物清单

路径相对仓库根目录。`d05/DWG-KG_D05_知识图谱数据包与导入_V0.1.md` 是本说明的副本，副本里的 `package/...` 仍相对 `d05/`。

| 路径 | 说明 |
|---|---|
| `DWG-KG_D05_知识图谱数据包与导入_V0.1.md` | 本说明文档 |
| `d05/package/manifest.json` | 包清单与计数 |
| `d05/package/CHANGELOG.md` | 包版本记录 |
| `d05/package/01_ontology/` | 类/关系/属性字典 CSV |
| `d05/package/02_vocabulary/` | Scene / SubScene / Mechanism / Parameter / Stage |
| `d05/package/03_rules/` | 安全边界、参数规则、适用性边 JSONL |
| `d05/package/04_evidence/` | 证据占位（无条款号） |
| `d05/package/05_schemas/` | Node / Relation / ApplicabilityEdge / Rule / Parameter / Evidence JSON Schema |
| `d05/package/06_neo4j/` | Neo4j 节点/关系 CSV、`import.cypher`（模板）、`import_load_csv.cypher`（可执行）、导入说明 |
| `d05/package/07_validation/` | `validate_package.py`、`validation_report.json`；`neo4j_import_query_report.md/.json`、查询原始输出 |
| `d05/work/` | 可复现生成脚本（`d05_data.py` + `generate_d05_package.py`） |

---

## 2. 依据交接文件的对应条款

| 交接条款 | D05 落实 |
|---|---|
| §10 D05：整理结构化数据包；校验编码、端点、类型、单位、证据与状态；验证导入和查询 | 数据包 + 离线校验已做；**本地 Neo4j 5.26.1 导入与查询已执行并通过核对** |
| §4 九场景编码保留 | Scene.csv 含 SC-EXC…SC-BUR 共 9 |
| §5 六机理与工艺/材料分层 | GroutingMechanism.csv 仅 GM-* |
| §6 十二条安全边界 | Safety_Boundary.csv = RB-SAFE-01…12；ENFORCES 映射到 PR-* |
| §8 适用性/证据/知识状态 | 适用性边含 grade 与 knowledge_status；无 approved |
| §9 知识数据管理 / D04 字段供 D05 映射 | Parameter / Rule 字段对齐 D04 §3 |
| D01 未完成项 8：Neo4j 节点/关系 CSV 与 JSON Schema | `06_neo4j/` + `05_schemas/` |
| D03：适用性边保存 grade、condition_expression、scope、evidence_refs、knowledge_status、uncertainty、reviewed_by、valid_from、supersedes | `CANDIDATE_MECHANISM.csv` 与 `Applicability_Edges.jsonl` |

---

## 3. 节点与关系数量（V0.1）

### 3.1 节点（Neo4j 节点 CSV 行数）

| 标签 | 数量 | 说明 |
|---|---|---|
| Scene | 9 | 九场景 |
| SubScene | 50 | D02 正式子编码 |
| GroutingMechanism | 6 | GM-PER…GM-MIX |
| Parameter | 14 | PA-* |
| ConstructionStage | 6 | ST-* |
| SafetyBoundary | 12 | RB-SAFE-01…12 |
| Rule | 39 | 27 条 PR-* + 12 条安全边界规则投影 |
| Evidence | 1 | 未核验占位，无条款号 |
| **合计** | **137** | |

### 3.2 关系

| 类型 | 数量 | 说明 |
|---|---|---|
| HAS_SUBSCENE | 50 | Scene → SubScene |
| CANDIDATE_MECHANISM | 300 | 50×6 适用性边（含必填属性） |
| ENFORCES | 15 | Rule → SafetyBoundary |
| REQUIRES_PARAMETER | 9 | Rule → Parameter |
| **合计** | **374** | |

### 3.3 仍为 U / 未核验

- D03 V0.3 **18 个补行**在数据包中保持六机理全 **U**，未新定级：  
  EXC-PRE, TBM-SEC, TBM-LOSS, TBM-TAIL, PUL-ANN, HDD-ADJ, SNK-VOID, SNK-ADJ, SUP-BACK, SUP-COMP, SUP-LEAK, PILE-FOUND, PILE-PIPE, PILE-EROS, LIN-VENT, LIN-FLOAT, LIN-EXT, BUR-PRE。
- 全部适用性边 `knowledge_status=draft`；规则为 `draft` 或 `reviewing`；**无 approved**。
- 证据仅占位；`page_or_clause` 为空。
- 参数 `value_slot` 统一为「待项目条件/试验确定」。

---

## 4. 校验结果

校验方式：`python3 d05/work/generate_d05_package.py`（生成时内嵌）或  
`python3 d05/package/07_validation/validate_package.py`（离线复跑）。

校验内容：
- 九场景 / 六机理 / 50 子类完整性与父场景端点；
- 适用性边数量 300、必填字段齐全、grade 合法、禁止 approved；
- 18 补行全 U；
- 关系端点引用完整性；
- 参数/规则不出现臆造数值；证据无条款号。

**本轮结果：passed = true；error_count = 0。**  
详见 `d05/package/07_validation/validation_report.json`。

---

## 5. 导入与查询（本机验证结果）

| 项 | 状态 |
|---|---|
| 本机 Neo4j | **已安装并启动**：Community **5.26.1**（官方 unix tarball + Temurin JDK 21；**未用 Docker**） |
| Neo4j 导入 | **已执行**：`import_load_csv.cypher`（原 `import.cypher` 模板保留） |
| 图查询 | **已执行**：节点 137、关系 374 等核对通过 |
| 报告 | `d05/package/07_validation/neo4j_import_query_report.md` / `.json`；原始输出 `d05/package/07_validation/neo4j_query_raw.txt` |

说明：本机验证实例位于 `d05/neo4j-runtime/`（未纳入本仓库），用于 D05 验收。已通过 Pull Request 提交到仓库，尚未合并进 main；不等于 approved。

---

## 6. 示例：适用性边字段（TBM-ANN → GM-FIL）

```json
{
  "relation_id": "REL-APP-TBM-ANN-GM-FIL",
  "from": "TBM-ANN",
  "to": "GM-FIL",
  "type": "CANDIDATE_MECHANISM",
  "grade": "A",
  "condition_expression": "",
  "scope": "D03矩阵初筛；子类=TBM-ANN；机理=GM-FIL",
  "evidence_refs": [],
  "knowledge_status": "draft",
  "uncertainty": "首要按 GM-FIL；不等于远场加固",
  "reviewed_by": null,
  "valid_from": "2026-12-15",
  "supersedes": null
}
```

---

## 7. 开放问题（转入交接 V0.7）

1. 将本机 Neo4j 验证流程固化到对外交付说明（当前仅本地验证）。
2. 18 个 U 补行在有依据后独立定级（禁止借用相邻等级）。
3. 规范条文核验后替换证据占位；补充 SRC-* 来源后再填 value_slot。
4. 材料/工艺/设备/风险/监测等节点在后续小版本扩展（本版优先场景—机理—规则骨架）。
5. D06 Agent 接入仍未开始。

---

## 8. 版本记录

| 版本 | 日期 | 变更 | 状态 |
|---|---|---|---|
| V0.1 | 2026-12-15 | 首版数据包、Schema、离线校验、Neo4j 模板；同日完成本地 Neo4j 5.26.1 导入与查询核对；无 approved | draft |
