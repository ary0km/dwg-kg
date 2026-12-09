---
title: DWG-KG D04 工程参数与风险规则库 V0.3
summary: 在 V0.2 基础上顺齐 D02 V0.2 / D03 V0.3：18 个原缺失子类改为「D03 V0.3 已补行列出，适用性仍为 U，补行未新定级」；拆行导致的 FIL 条件等级（EXC-BASE、SNK-EDGE/BOT、BUR-ADJ/FOUND）改为 U；引用文件名更新。无新数值、无 approved。
---

# DWG-KG D04 工程参数与风险规则库

**版本：** V0.3  
**更新日期：** 2026-12-09（Asia/Shanghai）  
**项目名称：** 给排水管网工程土体注浆加固知识图谱（DWG-KG）  
**前置依赖：** D01《项目章程与本体标准》V0.1；D02 场景知识卡 V0.2；D03 适用性矩阵 V0.3（用户确认阶段完成；本版已按 D02 编码对齐）；`DWG-KG_D02-D03_子类覆盖核对_V0.1.md`  
**知识审核状态（整册）：** `draft`（局部条目为 `reviewing`；**无一处** `approved`）  
**本版边界声明：** 已对照 D01/D02/D03 正文修订。仍无项目勘察/设计/试验数值来源。只给出**确定路径、所需输入、校核逻辑、禁止事项与规则字段**，不编造规范条文号、压力值、孔距、注浆量或经验系数。对原核对表缺失的 18 个 D02 子类：D03 V0.3 **已补行列出**，适用性仍为 **U**，补行未新定级，**不借用相邻子类 A/B/C**。拆行后 FIL 条件不匹配的子类（EXC-BASE、SNK-EDGE/BOT、BUR-ADJ/FOUND）按 D03 V0.3 改为 U。

> 本库面向后续 D05 数据包字段设计，不是数据库导入脚本。规则均带唯一编码。规范值、设计值、试验值、现场值、经验值必须分栏标记；本版无来源时数值栏统一写「待项目条件/试验确定」。

---

## 1. 目的与范围

### 1.1 目的
建立可被 Agent 与人工共同使用的工程参数确定路径与风险规则骨架，使后续建议能说明：
1. 参数如何定义、在何处量测；
2. 需要哪些输入数据才能确定或校核；
3. 何时触发风险、如何监测与处置；
4. 终止与复注如何综合判断；
5. 哪些情况属于非本类注浆任务或禁止臆造数值。

### 1.2 纳入范围（对齐交接第 10 节）
- 注浆压力确定方法及压力测点/定义（泵口、孔口、注浆段必须区分）。
- 注浆流量、注浆量的确定与校核方法。
- 孔距、排距、段长及注浆顺序的确定路径。
- 分地层、分工法的参数适用边界和试验验证。
- 风险触发条件、监测指标、异常处置和终止/复注规则。

### 1.3 明确不纳入本版
- 具体项目的设计计算书、试验报告数值填充。
- Neo4j/PostgreSQL 导入包（属 D05）。
- Agent 接入与验收测试执行（属 D06；本版仅预留字段供测试引用）。
- 将 HDD 钻井泥浆、顶管触变泥浆自动登记为地层加固注浆参数。

---

## 2. 编写原则与安全边界落实

### 2.1 参数来源分层标记（强制）

| 标记 | 含义 | 本版处理 |
|---|---|---|
| SRC-CODE | 规范/法规强制或推荐 | 仅写引用核验路径；未核验条文号不填写 |
| SRC-DES | 设计文件给定 | 记为输入字段，不自拟 |
| SRC-TEST | 现场试验/室内试验 | 记试验类型与判定逻辑 |
| SRC-FIELD | 施工现场实测与动态调整 | 记测点、频率、调整条件 |
| SRC-EXP | 手册/论文/经验 | 证据等级上限 E4；不得升为唯一终止条件 |

无来源时：**数值栏 =「待项目条件/试验确定」**，不得填数字或经验系数。

### 2.2 第 6 节十二条工程规则在本库中的落实入口

| 边界编号 | 摘要 | 本库落实规则编码 |
|---|---|---|
| B01 | HDD 钻井泥浆、顶管触变泥浆是施工介质，不自动算地层加固注浆 | RB-SAFE-01、PR-SCEN-HDD-001、PR-SCEN-TBM-001 |
| B02 | 顶管管周同步注浆主要为环隙充填，≠ 远场土体加固 | RB-SAFE-02、PR-SCEN-TBM-002 |
| B03 | 套管内牵引注浆通常不是主要措施 | RB-SAFE-03、PR-SCEN-PUL-001 |
| B04 | 沉井未到位时井壁外侧注浆可能增摩阻，须专项论证 | RB-SAFE-04、PR-SCEN-SNK-001 |
| B05 | 基坑止水帷幕 ≠ 围护接缝局部堵漏 | RB-SAFE-05、PR-SCEN-SUP-001 |
| B06 | 桩端/桩侧后注浆是桩基专用体系，不可直接套用既有桩周土体加固 | RB-SAFE-06、PR-SCEN-PILE-001 |
| B07 | 内衬环隙充填与管外土体加固分开建模 | RB-SAFE-07、PR-SCEN-LIN-001 |
| B08 | 碎裂管法优先施工参数与监测；补偿注浆非默认 | RB-SAFE-08、PR-SCEN-BUR-001 |
| B09 | 压力必须注明测点 | RB-SAFE-09、PR-PRES-001～003 |
| B10 | 终止不能只靠单一压力或累计注浆量 | RB-SAFE-10、PR-TERM-001 |
| B11 | 饮用水/地下水环境浆液须单独核验卫生、浸出与环境适用性 | RB-SAFE-11、PR-MAT-ENV-001 |
| B12 | 缺地层、水文、空间和试验数据时不得编造压力、孔距、注浆量 | RB-SAFE-12、PR-GATE-001 |

### 2.3 沿用等级与状态
- 适用性：A / B / C / D / N / U（定义见交接第 8.1 节）。
- 证据：E1–E4（见交接第 8.2 节）。
- 知识状态：`draft` / `reviewing` / `approved` / `deprecated` / `superseded` / `rejected`。  
  **本版全部条目仅为 `draft` 或 `reviewing`。**

### 2.4 九场景与六机理（不得删减、不得混级）

场景：SC-EXC、SC-TBM、SC-HDD、SC-PUL、SC-SNK、SC-SUP、SC-PILE、SC-LIN、SC-BUR。  
机理：GM-PER、GM-FRA、GM-COM、GM-JET、GM-FIL、GM-MIX。  
机理、工艺、材料分层；材料名或工艺名不得写入「机理」字段。

---

## 3. 规则编码与字段规范（供 D05 使用）

### 3.1 编码约定

| 前缀 | 类别 |
|---|---|
| RB-SAFE-## | 项目级安全边界（12 条） |
| PR-GATE-### | 缺数门禁 / 拒答触发 |
| PR-PRES-### | 压力定义、测点、确定路径 |
| PR-FLOW-### | 流量 |
| PR-VOL-### | 注浆量与校核 |
| PR-GEO-### | 孔距、排距、段长、顺序 |
| PR-STRATA-### | 分地层适用边界与试验 |
| PR-RISK-### | 风险触发与监测处置 |
| PR-TERM-### | 终止与复注 |
| PR-MAT-ENV-### | 材料环境/卫生适用 |
| PR-SCEN-\<SC\>-### | 场景专项参数/边界 |

示例：`PR-PRES-001`、`PR-SCEN-TBM-002`。

### 3.2 规则记录字段（单条）

| 字段名 | 说明 | 约束 |
|---|---|---|
| rule_id | 唯一编码 | 必填 |
| title | 规则名称 | 必填 |
| category | 压力/流量/量/几何/风险/终止/场景边界等 | 必填 |
| scenarios | 适用场景编码列表；空=跨场景通用但须再筛 | 用九编码 |
| mechanisms | 适用机理编码列表；空=与机理无关的门禁 | 用六编码；不可填材料名 |
| param_name | 参数名（中文） | 可空（纯程序规则） |
| parameter_id | D01 参数词汇编码 | 涉及注浆参数时必填 PA-*；见第 3.4 节 |
| subclass_codes | D02 正式子编码列表 | 场景专项规则建议填写；空=仅主场景级 |
| unit | 单位 | 须与 D01 11.4 一致或声明换算；无数值时仍可预填单位语义 |
| measure_point | 测点/定义 | 压力类必填：泵口/孔口/注浆段/其他(须说明) |
| determination_path | 确定方法路径（步骤化文字） | 必填 |
| required_inputs | 所需输入数据清单 | 必填 |
| check_logic | 校核逻辑（关系式含义，不含未给定系数） | 可空 |
| applicable_if | 适用条件 | 必填或写「待项目条件」 |
| exclude_if | 排除条件 | 必填；含 B01–B12 映射时写明 |
| risks | 相关风险 | 可空 |
| monitoring | 监测指标与动作 | 可空 |
| evidence_level | E1–E4 或「待核验」 | 本版多为「待核验」 |
| source_class | SRC-CODE/DES/TEST/FIELD/EXP 或「无」 | 必填 |
| value_slot | 数值占位 | 本版统一「待项目条件/试验确定」或「不适用(路径规则)」 |
| applicability | A/B/C/D/N/U | 路径规则可用 U |
| status | draft/reviewing/... | 本版仅 draft 或 reviewing |
| notes | 不确定性、缺口、禁止事项 | 建议填写 |

### 3.3 关系式写法约定
若需表达物理关系，只写**含义级关系**，例如：  
「注浆段有效压力应低于可能引起不可接受变形或劈裂失控的临界压力，临界值须由地层强度、埋深、邻近结构允许变形及试验确定」。  
**禁止**在本版填入未经项目给定的系数（如固定的 0.8、1.2 倍系数）或具体 MPa 数。


### 3.4 D01 参数词汇对齐（强制引用）

本版涉及注浆参数时，**parameter_id 必须引用 D01 第 11.4 节编码**，不得另造同义主键。D01 第 11.2 节参数属性（value_role、measure/method、source_ref、applicability、uncertainty 等）在规则记录中通过 source_class、measure_point、determination_path、notes 落实。

| D01 编码 | 参数名称 | 符号 | 单位/形式 | 本库主要规则入口 |
|---|---|---|---|---|
| PA-PRESS | 注浆压力 | P | MPa | PR-PRES-001～003；须带测点 |
| PA-FLOW | 注浆流量 | Q | L/min | PR-FLOW-001 |
| PA-VOLUME | 单孔注浆量 | V | L 或 m³ | PR-VOL-001～002 |
| PA-SPACING | 注浆孔距 | S | m | PR-GEO-001 |
| PA-ROWSPACE | 排距 | R | m | PR-GEO-001 |
| PA-DEPTH | 注浆深度 | H | m | PR-GEO-001；场景几何输入 |
| PA-SEGMENT | 注浆段长 | L | m | PR-GEO-001 |
| PA-WCRATIO | 水灰比 | W/C | 质量比 | 材料/配比路径（数值待项目） |
| PA-VISCOSITY | 浆液黏度 | μ | mPa·s | 材料/流变路径（数值待项目） |
| PA-GELTIME | 凝胶时间 | Tg | s 或 min | 材料/凝结路径（数值待项目） |
| PA-STOPPRESS | 终止压力 | Pe | MPa | PR-TERM-001；须带测点 |
| PA-STOPVOLUME | 终止注浆量 | Ve | L 或 m³ | PR-TERM-001；不得单独作为达标依据 |
| PA-RETURN | 回浆/返浆状态 | - | 枚举/描述 | PR-RISK-002、PR-TERM-001 |
| PA-LIFT | 分段提升距离 | - | mm 或 m | 工艺分段控制（与 PA-SEGMENT 区分） |

#### 3.4.1 V0.1 → V0.2 参数编码映射

| V0.1 写法（无统一主键） | V0.2 parameter_id | 说明 |
|---|---|---|
| param_name=注浆压力 | PA-PRESS | 保留中文名于 param_name |
| param_name=注浆流量 | PA-FLOW | 同上 |
| param_name=设计注浆量/实际累计注浆量；累计注浆量 | PA-VOLUME / PA-STOPVOLUME | 过程量用 PA-VOLUME；终止判定量用 PA-STOPVOLUME |
| param_name=孔距/排距/段长 | PA-SPACING / PA-ROWSPACE / PA-SEGMENT | 拆分为三个编码 |
| param_name=注浆顺序 | （无独立 PA） | 仍用 PR-GEO-002；属工序控制字段，不伪造成 PA 编码 |
| 终止压力（文内描述） | PA-STOPPRESS | 与 PA-PRESS 区分角色：value_role=终止/控制 |
| 水灰比/黏度/凝胶时间（场景卡提及） | PA-WCRATIO / PA-VISCOSITY / PA-GELTIME | V0.1 未单列规则主键，V0.2 登记词汇引用 |
| 抬升/分段提升 | PA-LIFT | 与变形监测抬升阈值区分：PA-LIFT 为工艺提升步距 |

压力测点编码继续使用本库 MP-PUMP / MP-HOLE / MP-ZONE，对应 D03 第 7.2 节与 D01「压力必须区分测点」要求。

---

## 4. 注浆压力：测点定义与确定路径

### 4.1 测点与定义（强制区分）

| 测点编码 | 名称 | 定义要点 | 常见误用 |
|---|---|---|---|
| MP-PUMP | 泵口压力 | 注浆泵出口或泵机组就近压力表读数 | 直接当作注浆段地层压力 |
| MP-HOLE | 孔口压力 | 注浆孔口装置处压力 | 忽略管路损失后与泵口混用 |
| MP-ZONE | 注浆段压力 | 注浆段深度处（或经管路损失修正后的等效段压） | 无测点依据时用泵口替代且不声明 |

规则：**任何压力参数输出必须带 measure_point 与 parameter_id=PA-PRESS（或 PA-STOPPRESS）；缺测点定义时状态不得高于 reviewing，且 Agent 应拒答或追问（见 PR-GATE / PR-PRES）。** 本条与 D03 第 7.2 节「压力字段必须显式定义」及 D01 第 11.4 节注记一致：未给测点、单位、零点/表压或沿程损失说明时，不允许跨项目比较或输出压力建议。

### 4.2 确定路径（无数值）

**路径 P-PRES-PATH-01（研究/设计阶段）**
1. 明确处理目标（止水、加固、充填、纠偏补偿等）与主导机理（六选一或多机理组合时分阶段声明）。
2. 收集地层渗透性、强度、埋深、地下水、邻近结构允许变形、空间净距。
3. 区分任务是否属于地层加固注浆（排除 B01 施工介质任务）。
4. 由设计提出目标压力区间的**测点定义**；若仅有泵口控制，须说明与孔口/注浆段的换算或监测替代方案。
5. 通过现场试验段（或先导孔）验证可注性、变形响应与压力—流量关系。
6. 形成「试验确认值 / 设计控制值 / 报警值 / 终止判据」分层，来源分别标记。

**路径 P-PRES-PATH-02（施工动态控制）**
1. 以设计/试验给定的测点与报警阈值为基线（本版阈值本身待填）。
2. 同步记录流量、累计注入量、返浆、地表/管线变形、邻近构筑物响应。
3. 压力异常升高而流量骤降：优先排查堵管、阀误关、串孔，再判断地层拒注。
4. 压力长期偏低而流量偏大：排查管路泄漏、串浆、空洞连通；必要时暂停并复核机理是否已转为非预期劈裂或流失。

### 4.3 压力类规则条目

#### PR-PRES-001 压力输出必须标注测点
| 字段 | 内容 |
|---|---|
| rule_id | PR-PRES-001 |
| title | 压力参数必须注明测点 |
| category | 压力 |
| scenarios | 全部九场景（再按任务筛选） |
| mechanisms | GM-PER,GM-FRA,GM-COM,GM-JET,GM-FIL,GM-MIX |
| param_name | 注浆压力 |
| parameter_id | PA-PRESS |
| unit | MPa（与 D01 一致；项目若用 kPa 须声明换算） |
| measure_point | 必须为 MP-PUMP / MP-HOLE / MP-ZONE 之一并写明 |
| determination_path | 选定控制测点 → 声明与其他测点关系 → 再谈数值确定 |
| required_inputs | 压力表位置说明、管路损失评估方式、控制文件中的测点定义 |
| check_logic | 若输出含压力数值或区间但无测点 → 判定为不合格输出 |
| applicable_if | 任何涉及压力控制的注浆任务 |
| exclude_if | 明确不涉及压力控制的纯材料拌合工序（仍建议记录） |
| risks | 测点混淆导致超压劈裂或欠压无效 |
| monitoring | 压力测点台账；标定记录 |
| evidence_level | 待核验（落实 B09） |
| source_class | 无（项目边界规则） |
| value_slot | 不适用(路径规则) |
| applicability | A（作为程序规则优先执行） |
| status | reviewing |
| notes | 对应边界 B09 |

#### PR-PRES-002 泵口、孔口、注浆段不得混称为同一控制值
| 字段 | 内容 |
|---|---|
| rule_id | PR-PRES-002 |
| title | 三类压力定义隔离 |
| category | 压力 |
| scenarios | 全部九场景 |
| mechanisms | 同上 |
| param_name | 泵口压力/孔口压力/注浆段压力 |
| unit | MPa |
| measure_point | 各自独立 |
| determination_path | 分字段存储；若需换算须给出管路损失与高差修正方法及验证 |
| required_inputs | 管路长度与直径、浆液流变参数（试验）、高程差、压力表精度 |
| check_logic | 未经验证的「泵口≈注浆段」声明 → 拒绝自动等同 |
| applicable_if | 存在长管路或深孔 |
| exclude_if | 无 |
| risks | 深孔时泵口高压被误读为段压已达标，或相反 |
| monitoring | 必要时孔口与泵口双表 |
| evidence_level | 待核验 |
| source_class | 无 |
| value_slot | 待项目条件/试验确定 |
| applicability | U（换算系数待定） |
| status | draft |
| notes | 系数与损失公式本版不给定 |

#### PR-PRES-003 压力上限须绑定变形与环境影响，而非孤立取值
| 字段 | 内容 |
|---|---|
| rule_id | PR-PRES-003 |
| title | 压力上限的条件绑定 |
| category | 压力 |
| scenarios | 全部九场景 |
| mechanisms | 尤以 GM-FRA,GM-COM,GM-JET 敏感；其他亦适用 |
| param_name | 控制压力上限 |
| unit | MPa |
| measure_point | 与设计控制测点一致 |
| determination_path | 目标机理 → 地层与埋深 → 邻近允许变形 → 试验段标定 → 分报警/停注阈值 |
| required_inputs | 勘察分层、地下水、邻近管线/构筑物、允许沉降/水平位移、试验段成果 |
| check_logic | 缺任一关键输入 → 不得给出数值上限，仅返回所需数据清单 |
| applicable_if | 需压力控制的加固/止水/劈裂/压密/旋喷等 |
| exclude_if | 纯重力充填且设计声明无压控要求（仍需防误压） |
| risks | 路面隆起、管线位移、构筑物开裂、浆液突涌 |
| monitoring | 变形监测与压力联动 |
| evidence_level | 待核验 |
| source_class | 无 |
| value_slot | 待项目条件/试验确定 |
| applicability | U |
| status | draft |
| notes | 落实 B12；不填经验 MPa |

---

## 5. 注浆流量与注浆量：确定与校核

### 5.1 流量确定路径（P-FLOW-PATH-01）
1. 明确主导机理：渗透可注性与流量关系不同于劈裂/压密/旋喷。
2. 设备能力与孔口装置额定流量仅为上限约束，不是地层需求流量。
3. 试验段建立「压力—流量—变形」响应曲线后，再定施工控制流量区间。
4. 流量突变必须与压力、返浆、串孔联合解释。

### 5.2 注浆量确定与校核路径（P-VOL-PATH-01）
1. **体积来源分类**：设计填充体积（环隙/空洞）、地层孔隙体积相关注入量、试验统计量、现场动态调整量——分栏，不混加。
2. **校核逻辑（含义级）**：  
   - 累计注入量应与目标处理体积、可注孔隙或设计填充空间、损失与浪费估计对照；  
   - 对照须声明假设（孔隙率、填充率、扩散范围等）来自 SRC-DES/TEST/EXP 哪一类；  
   - 本版不给出填充率或扩散半径数字。
3. **禁止**：用单一累计注浆量作为唯一成功标准（见终止规则）。

### 5.3 流量/注浆量规则条目

#### PR-FLOW-001 流量控制须与机理和压力联立
| 字段 | 内容 |
|---|---|
| rule_id | PR-FLOW-001 |
| title | 流量不孤立取值 |
| category | 流量 |
| scenarios | 全部九场景 |
| mechanisms | 六类均可，解释不同 |
| param_name | 注浆流量 |
| unit | L/min 或 m³/h（项目统一） |
| measure_point | 泵出口流量计或孔口计量（须声明） |
| determination_path | 见 P-FLOW-PATH-01 |
| required_inputs | 机理、试验段曲线、设备额定、孔口装置限制 |
| check_logic | 仅给流量无压力/变形约束 → 输出不合格 |
| applicable_if | 压力注浆类任务 |
| exclude_if | B01 施工介质循环流量（另册工艺参数，不入库为加固流量） |
| risks | 过高流量诱发非预期劈裂或浆液流失 |
| monitoring | 瞬时流量、累计流量 |
| evidence_level | 待核验 |
| source_class | 无 |
| value_slot | 待项目条件/试验确定 |
| applicability | U |
| status | draft |
| notes | |

#### PR-VOL-001 注浆量分来源校核
| 字段 | 内容 |
|---|---|
| rule_id | PR-VOL-001 |
| title | 注浆量按来源分类校核 |
| category | 注浆量 |
| scenarios | 全部九场景 |
| mechanisms | GM-FIL 强调几何填充；GM-PER/FRA/COM/JET/MIX 各用其假设 |
| param_name | 设计注浆量/实际累计注浆量 |
| unit | m³ |
| measure_point | 计量罐/流量计累计（声明精度与校准） |
| determination_path | 见 P-VOL-PATH-01 |
| required_inputs | 目标几何（环隙、空洞、加固范围假设）、地层参数来源、损失估计方法、计量方式 |
| check_logic | 实际量显著偏离设计量时，触发原因分析（串浆、空洞、拒注、计量误差），不得直接判定成功/失败 |
| applicable_if | 有注入量控制的任务 |
| exclude_if | 无注入计量的非注浆措施 |
| risks | 欠注无效、超注污染或变形 |
| monitoring | 分段累计、孔序累计 |
| evidence_level | 待核验 |
| source_class | 无 |
| value_slot | 待项目条件/试验确定 |
| applicability | U |
| status | draft |
| notes | 环隙充填任务须走 GM-FIL 几何路径，见 B02/B07 |

#### PR-VOL-002 禁止用单一累计量宣告达标
| 字段 | 内容 |
|---|---|
| rule_id | PR-VOL-002 |
| title | 累计量不得单独作为达标判据 |
| category | 注浆量/终止 |
| scenarios | 全部九场景 |
| mechanisms | 全部 |
| param_name | 累计注浆量 |
| unit | m³ |
| measure_point | 累计计量点 |
| determination_path | 必须与压力、流量过程、返浆、变形、检测效果联立 |
| required_inputs | 同终止规则 PR-TERM-001 |
| check_logic | 仅有累计量达标结论 → 拒绝 |
| applicable_if | 质量判定与终止 |
| exclude_if | 无 |
| risks | 假达标 |
| monitoring | 多指标 |
| evidence_level | 待核验 |
| source_class | 无（B10） |
| value_slot | 不适用(路径规则) |
| applicability | A（程序规则） |
| status | reviewing |
| notes | 与 PR-TERM-001 联动 |

---

## 6. 孔距、排距、段长与注浆顺序

### 6.1 确定路径（P-GEO-PATH-01）
1. 由处理目标与机理确定扩散/加固影响的**概念模型**（本版不给半径数值）。
2. 孔距、排距应使处理体连续或达到设计搭接要求；搭接率来自设计或试验，待填。
3. 段长受地层均质性、埋深变化、设备与袖阀/花管构造约束；分段原则先于数值。
4. 顺序一般遵循：先外围后内部、先下游后上游（止水）、先深后浅或设计规定；沉井、顶管洞门等有场景专项顺序约束。
5. 缺勘察分层与试验段时，**不得给出孔距/排距/段长数字**（B12）。

### 6.2 几何类规则

#### PR-GEO-001 孔距排距段长的输入门禁
| 字段 | 内容 |
|---|---|
| rule_id | PR-GEO-001 |
| title | 几何参数缺数门禁 |
| category | 几何布置 |
| scenarios | 全部九场景 |
| mechanisms | 与布孔相关的机理任务 |
| param_name | 孔距/排距/段长 |
| unit | m |
| measure_point | 不适用 |
| determination_path | P-GEO-PATH-01 |
| required_inputs | 处理范围、地层分层、主导机理、设计搭接要求、试验段扩散/加固体检测成果 |
| check_logic | 输入不足 → 返回 U + 数据清单，禁止输出数值 |
| applicable_if | 需要布孔的注浆 |
| exclude_if | 纯环隙定点灌注且设计已给定孔位（仍记录设计值来源 SRC-DES） |
| risks | 漏加固、搭接失效、过度加密导致扰动 |
| monitoring | 成孔偏斜、段位复核 |
| evidence_level | 待核验 |
| source_class | 无 |
| value_slot | 待项目条件/试验确定 |
| applicability | U |
| status | draft |
| notes | B12 |

#### PR-GEO-002 注浆顺序须写入场景与阶段
| 字段 | 内容 |
|---|---|
| rule_id | PR-GEO-002 |
| title | 顺序绑定场景与施工阶段 |
| category | 几何布置/顺序 |
| scenarios | 全部九场景 |
| mechanisms | 全部 |
| param_name | 注浆顺序 |
| unit | 不适用 |
| measure_point | 不适用 |
| determination_path | 识别场景 → 识别阶段（如沉井下沉中/到位后）→ 套用场景专项顺序约束 → 设计确认 |
| required_inputs | 场景编码、施工阶段、止水/加固目标、邻近风险对象 |
| check_logic | 沉井未到位井壁外侧注浆顺序未专项论证 → 阻断（B04） |
| applicable_if | 多孔/多段任务 |
| exclude_if | 单孔单次且无顺序议题 |
| risks | 封闭不良、偏压、阻沉、浆液驱赶不当 |
| monitoring | 孔序执行记录 |
| evidence_level | 待核验 |
| source_class | 无 |
| value_slot | 不适用(路径规则) |
| applicability | B |
| status | draft |
| notes | |

---

## 7. 分地层、分工法参数适用边界与试验验证

### 7.1 地层维度（描述性边界，无数值）

| 地层条件维度 | 对参数路径的影响 | 缺数据时 |
|---|---|---|
| 颗粒级配/渗透性 | 渗透可注性 vs 宜压密/劈裂/旋喷 | 标 U，索取渗透试验/级配 |
| 灵敏度/结构性黏土 | 扰动与强度损失风险抬升 | 提高监测密度要求，参数从严待试验 |
| 饱和软土 | 超孔压与变形敏感 | 压力/流量联立变形阈值 |
| 砾石/卵石/岩溶或空洞 | 浆液流失与突涌 | 先探后注；GM-FIL 与流失控制优先评估 |
| 填土杂填 | 空洞与不均质 | 先探测，用量校核加强 |
| 地下水位与水力梯度 | 浆液稀释、流失、环境污染路径 | 联动 B11 |

### 7.2 工法/机理维度（与 D03 衔接，本版不重做适用性矩阵）
- 参数库引用 D03 的适用性等级作为**前置筛选**，不在 D04 擅自改写 A/B/C/D/N/U。
- 若 D03 某条为 U 或未与 D02 子类核对完毕：D04 对应参数保持 U，并指向缺口清单。

### 7.3 试验验证最小集（路径，非指标值）

| 试验类型 | 目的 | 输出到参数库的字段 |
|---|---|---|
| 可注性/先导孔试验 | 压力—流量—扩散现象 | SRC-TEST 压力/流量区间（待填） |
| 浆液配比与凝胶/结石试验 | 材料可行性 | 材料参数，不含卫生结论时不得用于饮用水环境 |
| 环境监测/浸出（如适用） | B11 | PR-MAT-ENV-001 |
| 加固体或充填质量检测 | 效果验证 | 复注触发依据 |
| 变形监测试验段 | 压力上限标定 | PR-PRES-003 |

#### PR-STRATA-001 分地层参数必须可追溯到勘察与试验
| 字段 | 内容 |
|---|---|
| rule_id | PR-STRATA-001 |
| title | 地层条件追溯 |
| category | 适用边界 |
| scenarios | 全部 |
| mechanisms | 全部 |
| param_name | （多参数） |
| unit | — |
| measure_point | — |
| determination_path | 勘察分层编码 → 机理筛选(D03) → 试验段 → 参数赋值 |
| required_inputs | 岩土工程勘察报告分层与试验指标、地下水 |
| check_logic | 无地层编码支撑的参数表 → 不得 approved |
| applicable_if | 所有地层相关参数 |
| exclude_if | 纯结构物内部无地层交互且已声明（少见） |
| risks | 跨地层误用参数 |
| monitoring | 分段地层确认 |
| evidence_level | 待核验 |
| source_class | 无 |
| value_slot | 待项目条件/试验确定 |
| applicability | U |
| status | draft |
| notes | 本版无 D03 正文，不抄写其矩阵单元格 |

#### PR-STRATA-002 试验验证前不得固化施工控制值
| 字段 | 内容 |
|---|---|
| rule_id | PR-STRATA-002 |
| title | 试验前控制值冻结禁止 |
| category | 试验验证 |
| scenarios | 全部 |
| mechanisms | 全部 |
| determination_path | 设计预估值(SRC-DES)仅可作试验初值 → 试验确认后升为施工控制值并改 source_class |
| required_inputs | 试验方案、测点布置、合格判据框架 |
| check_logic | status 欲升至 approved 但无 SRC-TEST/FIELD → 拒绝 |
| applicable_if | 拟用于施工的压力/流量/孔距等 |
| exclude_if | 仅文档研究用的路径规则 |
| value_slot | 待项目条件/试验确定 |
| status | reviewing |
| notes | 本版全部不可 approved |

---

## 8. 风险触发、监测、异常处置、终止与复注

### 8.1 通用风险触发逻辑（无阈值）

触发类别示例（指标阈值待项目确定）：
1. 压力在控制测点超过报警级或出现异常脉冲。
2. 流量异常（突增/突降）伴随返浆异常。
3. 地表、管线、建（构）筑物变形超报警。
4. 浆液从非预期点冒出、串孔、窜入排水/电缆通道。
5. 水质/环境监测异常（涉饮用水或敏感水体）。
6. 设备压力表失效、计量中断——视为控制失效，停注。

### 8.2 监测指标框架

| 监测对象 | 典型指标（名称级） | 与参数联动 |
|---|---|---|
| 注浆过程 | 泵口/孔口压力、流量、累计、返浆 | PR-PRES/FLOW/VOL |
| 地面与道路 | 沉降/隆起 | 压力上限 |
| 既有管线 | 竖向/水平位移、应变（若有） | 顺序与分段 |
| 建（构）筑物 | 裂缝、倾斜、沉降 | 停注阈值 |
| 地下水/环境 | 水位、浊度、特征离子/pH（项目定） | B11 |
| 成孔质量 | 孔深、段位、封闭性 | 几何与终止 |

阈值列：一律「待项目条件/试验确定」。

### 8.3 异常处置阶梯（程序）
1. **立即停注**条件：控制失效、变形急变、人员安全、环境失控迹象。  
2. **降压/减速**条件：接近报警但未失控，且设计允许动态调整。  
3. **排查**：堵管、串浆、设备、地层突变。  
4. **报告与方案调整**：变更测点控制值必须回到 SRC-DES/TEST 流程，禁止口头改数无记录。  
5. **复注**：仅在原因清楚、封孔/引流/补孔措施落实、监测恢复后，按 PR-TERM 复注条件执行。

### 8.4 终止与复注规则条目

#### PR-TERM-001 综合终止判据
| 字段 | 内容 |
|---|---|
| rule_id | PR-TERM-001 |
| title | 终止必须多指标综合 |
| category | 终止 |
| scenarios | 全部 |
| mechanisms | 全部 |
| param_name | 终止判定 |
| unit | — |
| measure_point | 与控制压力测点一致者须列出 |
| determination_path | 同时评估：压力过程、流量过程、累计注入量、返浆情况、变形/邻近响应、目标效果检测（设计规定的抽检） |
| required_inputs | 设计终止条款、试验段经验、实时监测 |
| check_logic | 仅压力达标或仅累计量达标 → 不得终止为“合格结束” |
| applicable_if | 所有注浆结束判定 |
| exclude_if | 无 |
| risks | 假结束、欠注、隐患 |
| monitoring | 结束前监测复核 |
| evidence_level | 待核验 |
| source_class | 无（B10） |
| value_slot | 不适用(路径规则) |
| applicability | A（程序） |
| status | reviewing |
| notes | B10 |

#### PR-TERM-002 复注触发与约束
| 字段 | 内容 |
|---|---|
| rule_id | PR-TERM-002 |
| title | 复注条件 |
| category | 复注 |
| scenarios | 全部 |
| mechanisms | 按原任务机理；若改机理须重新适用性评估(D03) |
| determination_path | 效果检测不达标或后期沉降/渗漏再现 → 分析原因 → 更新孔位/材料/压力路径 → 监测保护下复注 |
| required_inputs | 检测报告、原因分析、更新后的参数来源标记 |
| check_logic | 原因不明的重复加压复注 → 禁止 |
| exclude_if | 碎裂管法场景下不得把补偿注浆设为默认复注手段（B08） |
| value_slot | 待项目条件/试验确定 |
| status | draft |
| notes | 与 PR-SCEN-BUR-001 交叉 |

#### PR-RISK-001 变形—停注联动
| 字段 | 内容 |
|---|---|
| rule_id | PR-RISK-001 |
| title | 变形报警联动停注 |
| category | 风险 |
| scenarios | 全部（尤其 SC-EXC,SC-TBM,SC-SUP,SC-BUR,SC-LIN） |
| mechanisms | 全部 |
| determination_path | 监测报警 → 立即评估是否停注 → 记录压力流量状态 → 上报 |
| required_inputs | 监测控制网、报警阈值（SRC-DES）、应急联系 |
| value_slot | 报警阈值待项目条件/试验确定 |
| status | draft |
| notes | |

#### PR-RISK-002 非预期冒浆/串孔处置
| 字段 | 内容 |
|---|---|
| rule_id | PR-RISK-002 |
| title | 冒浆串孔异常处置 |
| category | 风险 |
| determination_path | 发现冒浆/串孔 → 停注或降压 → 封堵/引流 → 复盘孔间连通与段长 → 调整顺序或浆液（来源可追溯） |
| required_inputs | 孔位图、封闭质量记录 |
| status | draft |
| value_slot | 不适用(路径规则) |
| notes | |

#### PR-GATE-001 缺数拒答门禁
| 字段 | 内容 |
|---|---|
| rule_id | PR-GATE-001 |
| title | 缺少关键数据时禁止输出压力/孔距/注浆量数值 |
| category | 门禁 |
| scenarios | 全部 |
| mechanisms | 全部 |
| determination_path | 检查 required_inputs 完备性 → 不完备则输出缺口清单与路径，不输出数值 |
| required_inputs | 地层、水文、空间位置、施工阶段、试验或设计依据 |
| check_logic | 完备性失败 → 阻断数值回答 |
| source_class | 无（B12） |
| value_slot | 不适用(路径规则) |
| applicability | A |
| status | reviewing |
| notes | Agent 验收关键规则候选 |

#### PR-MAT-ENV-001 饮用水与地下水环境材料核验
| 字段 | 内容 |
|---|---|
| rule_id | PR-MAT-ENV-001 |
| title | 环境与卫生适用性单独核验 |
| category | 材料环境 |
| scenarios | 全部；给排水相关尤甚 |
| mechanisms | 全部（材料层） |
| determination_path | 识别是否影响饮用水/地下水 → 索取卫生、浸出、环境适用性证明 → 未核验不得选用该浆液进入加固建议 |
| required_inputs | 材料检测报告、适用水环境说明、规范/卫生标准核验记录（版本待核） |
| exclude_if | 明确无水环境影响且有设计确认（仍建议记录） |
| source_class | 无（B11） |
| value_slot | 待项目条件/试验确定 |
| status | reviewing |
| notes | 不在本版填写具体限值 |

---

## 9. 场景专项规则（落实 B01–B08，保留九编码）

### 9.1 RB-SAFE 边界条目（摘要表）

| rule_id | 边界 | status |
|---|---|---|
| RB-SAFE-01 | 施工介质 ≠ 地层加固注浆 | reviewing |
| RB-SAFE-02 | 管周同步注浆 ≠ 远场加固 | reviewing |
| RB-SAFE-03 | 套管内牵引注浆通常非主要措施 | reviewing |
| RB-SAFE-04 | 沉井未到位外侧注浆须专项论证 | reviewing |
| RB-SAFE-05 | 止水帷幕 ≠ 接缝局部堵漏 | reviewing |
| RB-SAFE-06 | 桩端桩侧后注浆 ≠ 既有桩周土体加固套用 | reviewing |
| RB-SAFE-07 | 内衬环隙充填与管外加固分模 | reviewing |
| RB-SAFE-08 | 碎裂管法补偿注浆非默认 | reviewing |
| RB-SAFE-09 | 压力注明测点 | reviewing |
| RB-SAFE-10 | 终止多指标 | reviewing |
| RB-SAFE-11 | 浆液环境卫生核验 | reviewing |
| RB-SAFE-12 | 缺数不编造 | reviewing |

每条 RB-SAFE 的 determination_path 均为：识别任务类型 → 匹配边界 → 不符则改任务分类或阻断加固参数输出。value_slot=不适用(路径规则)。evidence_level=待核验。

### 9.2 场景规则详表

#### PR-SCEN-EXC-001 沟槽场景参数关注点（挂接 D02 子编码）
- scenarios: SC-EXC
- subclass_codes: EXC-PRE, EXC-WALL, EXC-BOT, EXC-BASE, EXC-VOID, EXC-ADJ
- parameter_id（按 D02「关键参数及确定方法」吸收，无数值）: PA-PRESS, PA-FLOW, PA-VOLUME, PA-SPACING, PA-DEPTH, PA-SEGMENT, PA-WCRATIO, PA-GELTIME；变形控制阈值为监测字段而非 PA 编码
- 确定路径要点（来自 D02 §1.10）: 压力←劈裂/抬升风险+孔口与管路损失+试验；流量←吸浆能力+流变性+试验段；单孔/单段量←目标体积+扩散/充填模型+反馈；孔距/孔深/段长←目标范围+分层+有效扩散半径试验；配比/凝结←强度可灌性与环境；须记录深度、地下水、设备压力定义、监测响应、返浆等
- 适用性引用: EXC-WALL/BOT/ADJ 照抄 D03 V0.3；EXC-VOID 保留 FIL=B（已有脱空）；**EXC-BASE：FIL 按 D03 V0.3 拆行改为 U**（原合并行「已有脱空」条件不继承给纯管基）；**EXC-PRE：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级，不借用相邻子类 A/B/C**
- status: reviewing

#### PR-SCEN-TBM-001 顶管触变泥浆不入库为加固压力参数
- scenarios: SC-TBM；关联排除任务（非 D02 子编码主键）: D03 临时行「SC-TBM-触变泥浆减阻」
- exclude_if: 名称含泥浆但任务为减阻/支护介质（B01 / RB-SAFE-01）
- 若用户问“注浆加固参数”却指向触变泥浆循环：返回 N 并解释
- status: reviewing

#### PR-SCEN-TBM-002 管周同步注浆按 GM-FIL 环隙充填建模
- scenarios: SC-TBM；subclass_codes: TBM-ANN
- mechanisms: GM-FIL（默认建模）；parameter_id: PA-VOLUME（环隙体积校核）, PA-PRESS（须测点）, PA-FLOW, PA-WCRATIO/黏度类流变字段
- 吸收 D02 §2.10：环隙理论体积、同步注浆量、压力（埋深/水土压/管路损失/抗浮抗偏移）、时机、配比、二次注浆量与压力
- 不得自动挂接远场加固参数集（B02）。确需管外加固须单列任务
- 适用性: 照抄 D03 V0.3 对 TBM-ANN（FIL=A 等；别名原 SC-TBM-管周环隙同步注浆）
- status: reviewing

#### PR-SCEN-TBM-003 洞门/掌子面/二次与损失类子类分列
- subclass_codes: TBM-PORTAL, TBM-FACE, TBM-SEC, TBM-LOSS, TBM-TAIL
- TBM-PORTAL / TBM-FACE：引用 D03 V0.3 已映射等级；参数路径同通用 PR-PRES/GEO，另加洞门结构与掌子面支护条件输入
- **TBM-SEC / TBM-LOSS / TBM-TAIL：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级，不借用 TBM-ANN 的 A/B/C**；仍可按空隙定位、沉降趋势、既有注浆记录建立确定路径（D02 §2.10 二次注浆条），数值待项目
- status: draft

#### PR-SCEN-HDD-001 HDD 钻井泥浆参数隔离
- scenarios: SC-HDD；subclass_codes: HDD-PILOT, HDD-REAM, HDD-PULL, HDD-FLUID
- 上述子类在 D03 V0.3 映射为 N（施工介质；由原合并行拆出并承袭）。泥浆压力/流量**不**进入加固用 PA-PRESS/PA-FLOW 推荐链（B01）
- D02 §3.10 的导向轨迹、扩孔级配、泥浆性能、回拖力等保留为 HDD 工艺参数，与地层加固注浆参数分库
- **HDD-ADJ：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级**；邻近保护不得默认注浆
- D03 独有「沉降严格区域环空间隙泥浆置换」行：非 D02 主键；来源未核实，本库仅登记为待验证候选任务，不赋正式子编码
- status: reviewing

#### PR-SCEN-PUL-001 套管内牵引优先非注浆措施
- scenarios: SC-PUL；subclass_codes: PUL-CASING, PUL-ANN
- PUL-CASING：对照 D03 V0.3 正式行 N；通径/错台与摩擦/牵引路径作为问题侧面写入依据（B03）
- **PUL-ANN：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级**；若设计明确要求套管—管道间隙充填，按 GM-FIL 另开任务并走通用充填路径，不借用通径行的 N 否定一切间隙设计任务，也不升级为 A/B
- status: reviewing

#### PR-SCEN-SNK-001 沉井阶段门禁与子类挂接
- scenarios: SC-SNK；subclass_codes: SNK-WALL, SNK-EDGE, SNK-BOT, SNK-SEAL, SNK-VOID, SNK-ADJ
- 吸收 D02 §4.10：压力/流量/注浆量/孔距/孔深/分段/凝结须据井深、井壁、分层、水头、井内外压差与试验确定；井壁外侧须校核附加侧向作用、摩阻、偏斜抬升、流失风险
- SNK-WALL：若阶段=下沉未到位 → 默认阻断 unless 专项论证（B04）；已到位后不得静默套用「未到位」等级，适用性另判 U（与 D03 V0.3 一致）
- SNK-SEAL：引用 D03 V0.3；可含 FIL 相关目标
- SNK-EDGE / SNK-BOT：**FIL 按 D03 V0.3 拆行改为 U**（原合并行「封底空隙」条件不自动继承；封底空隙语义对应 SNK-SEAL）；其余无条件 C 承袭合并行、未独立重定级
- **SNK-VOID / SNK-ADJ：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级，不借用相邻等级**
- status: reviewing

#### PR-SCEN-SUP-001 帷幕与接缝堵漏分任务（子类挂接）
- scenarios: SC-SUP；subclass_codes: SUP-CUR, SUP-JNT, SUP-BOT, SUP-HEV, SUP-BACK, SUP-COMP, SUP-LEAK
- 吸收 D02 §5.10：帷幕深度厚度搭接；孔距排距孔深；压力；配比凝结；注浆量；坑底范围须验算
- parameter_id: PA-SPACING, PA-ROWSPACE, PA-DEPTH, PA-PRESS, PA-VOLUME, PA-GELTIME, PA-WCRATIO 等
- SUP-CUR 与 SUP-JNT 参数集不得未经验证共享（B05）
- **SUP-BACK / SUP-COMP / SUP-LEAK：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级**；SUP-LEAK 不得自动等同 SUP-JNT 已定级结论
- status: reviewing

#### PR-SCEN-PILE-001 后注浆与桩周土体加固隔离（子类挂接）
- scenarios: SC-PILE；subclass_codes: PILE-END, PILE-SIDE, PILE-ADJ, PILE-FOUND, PILE-PIPE, PILE-EROS
- PILE-END/SIDE：走桩基专用后注浆字段与检测逻辑（D02 §6.10）；D03 带*等级不得当作既有桩周加固结论（B06）
- PILE-ADJ：独立任务；压力须标明测点
- **PILE-FOUND / PILE-PIPE / PILE-EROS：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级**；冲刷淘空常需先进入水流/防护链
- status: reviewing

#### PR-SCEN-LIN-001 环隙充填 vs 管外加固（子类挂接）
- scenarios: SC-LIN；subclass_codes: LIN-ANN, LIN-END, LIN-VENT, LIN-VOID, LIN-FLOAT, LIN-EXT
- 吸收 D02 §7.9：环隙理论体积、设计充填量、压力（内衬允许外压等）、顺序、浆液性能、养护
- parameter_id: PA-VOLUME, PA-PRESS, PA-FLOW, PA-RETURN；顺序走 PR-GEO-002
- LIN-ANN：引用 D03 V0.3
- LIN-END / LIN-VOID：D03 V0.3 已拆行，等级承袭原合并行、未独立重定级
- **LIN-VENT / LIN-FLOAT / LIN-EXT：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级**；LIN-EXT 禁止借用 LIN-ANN 的 FIL=A（B07）
- status: reviewing

#### PR-SCEN-BUR-001 碎裂管法补偿注浆非默认（子类挂接）
- scenarios: SC-BUR；subclass_codes: BUR-EXP, BUR-SOIL, BUR-ADJ, BUR-FOUND, BUR-PRE, BUR-COMP
- BUR-EXP/SOIL：D03 V0.3 为 N（拆行承袭）；优先扩径比、影响范围、允许变形、施工速度与牵引力（D02 §8.10）；BUR-SOIL 若转补偿应走 BUR-COMP
- BUR-COMP：仅在已证实变形/空隙且专项设计后进入注浆参数路径；可引用 D03 V0.3 FIL=B（已证实空隙）
- BUR-ADJ / BUR-FOUND：**FIL 按 D03 V0.3 拆行改为 U**（保护≠默认补偿注浆；「已证实空隙」条件不自动给保护任务）；无条件 C/D 承袭合并行、未独立重定级；进入注浆参数路径前仍须专项设计与监测证据
- **BUR-PRE：D03 V0.3 已补行列出，适用性仍为 U，补行未新定级**；预加固须论证，不得默认
- 补偿注浆进入 PR-TERM-002 前必须有监测触发证据（B08）
- status: reviewing

---

## 10. 规则索引总表（本版）

| rule_id | 标题 | status |
|---|---|---|
| RB-SAFE-01～12 | 十二条安全边界 | reviewing |
| PR-GATE-001 | 缺数拒答门禁 | reviewing |
| PR-PRES-001 | 压力必须注明测点 | reviewing |
| PR-PRES-002 | 三类压力定义隔离 | draft |
| PR-PRES-003 | 压力上限条件绑定 | draft |
| PR-FLOW-001 | 流量与机理压力联立 | draft |
| PR-VOL-001 | 注浆量分来源校核 | draft |
| PR-VOL-002 | 累计量不得单独达标 | reviewing |
| PR-GEO-001 | 孔距排距段长门禁 | draft |
| PR-GEO-002 | 顺序绑定场景阶段 | draft |
| PR-STRATA-001 | 地层条件追溯 | draft |
| PR-STRATA-002 | 试验前不得固化控制值 | reviewing |
| PR-RISK-001 | 变形停注联动 | draft |
| PR-RISK-002 | 冒浆串孔处置 | draft |
| PR-TERM-001 | 综合终止判据 | reviewing |
| PR-TERM-002 | 复注条件 | draft |
| PR-MAT-ENV-001 | 环境卫生核验 | reviewing |
| PR-SCEN-EXC-001 | 沟槽关注点 | draft |
| PR-SCEN-TBM-001 | 触变泥浆隔离 | reviewing |
| PR-SCEN-TBM-002 | 同步注浆按充填建模 | reviewing |
| PR-SCEN-TBM-003 | 洞门/掌子面/二次损失盾尾分列 | draft |
| PR-SCEN-HDD-001 | 钻井泥浆隔离 | reviewing |
| PR-SCEN-PUL-001 | 牵引优先非注浆 | draft |
| PR-SCEN-SNK-001 | 沉井阶段门禁 | reviewing |
| PR-SCEN-SUP-001 | 帷幕与堵漏分任务 | reviewing |
| PR-SCEN-PILE-001 | 后注浆隔离 | reviewing |
| PR-SCEN-LIN-001 | 环隙与管外分模 | reviewing |
| PR-SCEN-BUR-001 | 补偿注浆非默认 | reviewing |

---

## 11. 与 D05/D06 的接口说明

### 11.1 D05 预期使用方式
- 将第 3.2 节字段映射为表结构；rule_id 为主键。  
- scenarios / mechanisms 用关联表，避免字符串拆分丢失。  
- value_slot 在有 SRC-* 依据前保持空或「待确定」枚举，禁止默认为 0。  
- 本文件 **不是** 导入成品。

### 11.2 D06 Agent 行为期望（验收候选，未执行）
1. 问压力必问/必答测点。  
2. 缺地层水文空间试验数据时拒给孔距压力注浆量数值。  
3. 识别 B01–B08 场景误分类并纠正。  
4. 终止建议必须多指标。  
5. 不引用本版不存在的规范条文号。

---

## 12. 本版缺口与诚实声明

1. **D02↔D03 编码对齐已落实到 D03 V0.3**：正式子类行 50 项已列出；原缺失 18 项已补行仍为 U（见核对 V0.1 与 D03 V0.3）。本库对 18 项表述为「已补行列出、适用性仍 U、补行未新定级」，不再写「D03 无对应行」。
2. **未提供项目勘察/设计/试验资料**：所有 value_slot 仍为空或「待项目条件/试验确定」。
3. **未核验具体规范版本与条文**：证据等级多为「待核验」；D03 提及的特定地方规程摘录不升为 SRC-CODE。
4. **用户确认 D03 阶段完成 ≠ D03 全面验证**：正式子类行对齐列出 ≠ 适用性已判定完成；本库引用 D03 第 7 节路径与 V0.3 等级，不宣称 approved。
5. **知识状态：无 approved**。

## 13. 与 D03 第 7 节的一致性声明

| D03 条款 | D04 落实 |
|---|---|
| 7.1 参数确定路径九步 | 与本库 P-PRES-PATH、PR-STRATA、PR-GATE、PR-TERM 同向；缺数不输出数值 |
| 7.2 压力字段显式定义 | MP-PUMP/HOLE/ZONE + PA-PRESS/PA-STOPPRESS；缺测点拒答 |
| 7.3 终止与异常控制 | PR-TERM-001/002、PR-RISK-*；禁止单一压力或累计量终止 |

## 14. 版本记录

| 版本 | 日期（Asia/Shanghai） | 说明 |
|---|---|---|
| V0.1 | 2026-12-09 | 初版：路径、测点、风险终止、十二条边界与 D05 字段骨架；当时缺 D01/D02/D03 正文。 |
| V0.2 | 2026-12-09 | 对齐 D01 PA-* 与 11.2 属性；按 D02 正式子编码挂接场景参数路径；吸收 D03 §7；纳入核对表 32/18 映射结果；新增 PR-SCEN-TBM-003；对缺失子类强制 U；状态仍为 draft/reviewing。 |
| V0.3 | 2026-12-09 | 顺齐 D02 V0.2 / D03 V0.3：18 项改为「已补行列出、仍 U、未新定级」；EXC-BASE、SNK-EDGE/BOT、BUR-ADJ/FOUND 的 FIL 按拆行改为 U；引用文件名更新；无新数值、无 approved。 |

---

**本册结论：** D04 V0.3 顺齐了 D02 V0.2 / D03 V0.3 的子类编码对齐与条件等级拆行结果；在项目条件、试验与规范核验完成前，不得作为施工批准或数值依据。无 approved。
