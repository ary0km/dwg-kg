# 给排水管网工程土体注浆加固知识图谱项目
## 项目章程与首期成果：本体及标准词汇框架 V0.1

- 项目代号：DWG-KG
- 项目名称：给排水管网工程土体注浆加固知识图谱
- 文档类型：项目章程 + 首期本体标准
- 版本：V0.1（讨论稿）
- 日期：2026-12-06
- 状态：首期基线，待专业审查
- 适用范围：中国大陆给水、排水管网及其附属构筑物的新建、改造、修复工程

> 本文件用于建立知识组织和 Agent 检索框架，不构成施工图设计文件、专项施工方案或注浆参数设计依据。所有工程参数须结合勘察、设计、试验、监测和适用标准确定。

---

# 第一部分 项目化管理

## 1. 项目定位

建设一套面向给排水管网工程的、可持续扩展的工程知识底座。以工程场景为入口，以地层—水文—空间—施工阶段为条件，以注浆机理、材料、工艺和参数为技术手段，以风险控制、检测验收和规范证据为约束，为专业 Agent 提供可追溯的工程判断能力。

项目不是注浆百科或文档向量库，而是由以下部分构成的工程知识系统：

1. 本体与标准词汇：统一概念、命名、定义和分类边界。
2. 知识图谱：表达工程对象、场景、工艺、材料、风险、标准之间的关系。
3. 工程规则库：表达适用条件、排除条件、参数约束、工序依赖和风险响应。
4. 证据库：保存规范条款、试验报告、设计文件、工程案例及来源。
5. Agent 接口：支持自然语言场景识别、知识检索、规则校核和答案生成。
6. 维护审核机制：控制知识来源、版本、变更和专业审核。

## 2. 项目目标

### 2.1 总体目标

用户输入施工方式、工程对象、地层条件、地下水条件、现场问题和加固目标后，Agent 能够：

- 识别施工场景、施工阶段和空间位置；
- 识别地层、水文、工程对象及周边敏感目标；
- 判断问题机理与是否需要注浆；
- 检索候选工艺并核对适用条件和排除条件；
- 获取材料性能、参数定义和参数确定方法；
- 识别施工风险、监测项目、停注条件和应急措施；
- 关联规范条文、试验依据及工程案例；
- 明确区分规范要求、设计值、试验值、案例值和经验值；
- 对缺失数据提出针对性补充要求；
- 输出有边界、有证据、可复核的工程技术建议。

### 2.2 第一阶段目标

第一阶段不追求自动完成注浆设计，先完成知识模型和数据标准，使后续数据能够持续录入、查询、审核和被 Agent 调用。

第一阶段验收成果：

| 编号 | 成果 | 验收要求 |
|---|---|---|
| D01 | 项目章程及范围说明 | 明确边界、角色、里程碑和验收方式 |
| D02 | 本体模型 | 核心类、子类、属性、关系定义完整 |
| D03 | 标准词汇表 | 每个术语有唯一编码、标准名、定义和同义词 |
| D04 | 关系字典 | 关系有方向、定义、适用域和值域 |
| D05 | 数据结构规范 | 节点、关系、证据、参数可机器读取 |
| D06 | 场景知识样例 | 至少覆盖开挖、顶管、牵引管、沉井、支护、桩基、内衬、裂管 |
| D07 | Agent 查询样例 | 能从自然语言问题映射到场景、条件、风险和证据 |

## 3. 项目范围

### 3.1 纳入范围

八类主要施工场景：

1. 沟槽开挖及管道基础施工；
2. 顶管施工；
3. 水平定向钻、牵引管及其他牵引敷设；
4. 沉井施工；
5. 基坑支护及止水体系；
6. 架空管桥桩基及邻近地层施工；
7. 管道内衬修复及环隙充填；
8. 碎（裂）管法修复更新。

横向专业知识：

- 工程对象及空间区域；
- 地层分类及土体物理力学性质；
- 地下水类型、水压力及渗流条件；
- 病害、失稳模式和地层响应；
- 注浆机理、浆液材料、施工工艺和设备；
- 施工参数、试验、监测、质量检测及验收；
- 风险、预防、应急和工序约束；
- 法规、标准、设计文件、试验报告和案例证据。

### 3.2 暂不纳入第一阶段

- 自动生成可直接施工的注浆施工图；
- 在缺少勘察数据时自动给出确定注浆压力、孔距、注浆量；
- 替代岩土工程师进行地层稳定、抗浮、抗突涌和结构验算；
- 自动判定所有标准条文的法律效力；
- 自动把单一工程案例推广为通用设计参数；
- 对所有化学浆液的环境安全性作无条件判断。

## 4. 项目工作分解结构（WBS）

| WBS | 工作包 | 主要任务 | 主要输出 |
|---|---|---|---|
| 1.0 | 项目治理 | 范围、角色、版本、审核流程 | 项目章程 |
| 2.0 | 术语标准化 | 术语收集、去重、同义词映射、编码 | 词汇表 |
| 3.0 | 本体建模 | 类、子类、属性、关系、约束 | 本体模型 |
| 4.0 | 场景建模 | 八类施工场景拆分及场景模板 | 场景知识包 |
| 5.0 | 工艺知识 | 机理、材料、工艺、设备及适用性 | 工艺知识包 |
| 6.0 | 参数知识 | 参数定义、单位、值类型、来源和边界 | 参数字典 |
| 7.0 | 风险与质量 | 风险链、监测、检测、验收和应急 | 风险规则库 |
| 8.0 | 证据管理 | 标准条文、试验、案例、版本和状态 | 证据库 |
| 9.0 | 数据实现 | JSON Schema、CSV模板、图数据库导入 | 数据包 |
| 10.0 | Agent 集成 | 场景抽取、图查询、规则校核、答案模板 | Agent 原型 |
| 11.0 | 验证迭代 | 专家评审、测试题、错误分析、更新 | 验收报告 |

## 5. 里程碑与阶段门

| 阶段 | 重点 | 阶段门 |
|---|---|---|
| P0 项目定义 | 范围、术语原则、数据治理 | 范围获确认 |
| P1 本体基线 | 核心本体、关系、编码和属性 | 术语与模型通过评审 |
| P2 场景知识 | 八大场景和典型问题知识链 | 场景覆盖检查通过 |
| P3 工程规则 | 适用性、排除、风险、参数规则 | 规则有条件、有证据 |
| P4 证据入库 | 规范、案例、试验数据 | 来源和有效性可追溯 |
| P5 Agent 原型 | 检索、规则、生成、引用 | 测试问题通过率达标 |
| P6 运行维护 | 版本、审核、反馈和回写 | 形成持续维护机制 |

建议先完成 P0、P1，再批量录入专业知识。未经本体评审，不建议大量导入未经清洗的文档或案例。

## 6. 项目角色与审核职责

| 角色 | 职责 |
|---|---|
| 项目负责人 | 范围、优先级、版本和交付验收 |
| 岩土专业审核人 | 地层、地下水、加固机理、参数和风险审核 |
| 给排水专业审核人 | 管网施工场景、管道结构及修复工艺审核 |
| 标准管理员 | 标准版本、条款状态、引用和更新 |
| 知识工程人员 | 本体、编码、数据清洗、关系和导入 |
| Agent 开发人员 | 查询接口、规则调用、输出和测试 |
| 使用工程师 | 提供真实问题、案例反馈和验收意见 |

一条知识可以由多人录入，但关键工程规则必须经过对应专业审核后才能标记为“已审核”。

## 7. 知识质量与状态管理

### 7.1 知识状态

- `draft`：草稿，未经审核；
- `reviewing`：审核中；
- `approved`：已审核，可供 Agent 使用；
- `deprecated`：已废弃，不再作为当前推荐依据；
- `superseded`：被新版本替代；
- `rejected`：审核不通过。

### 7.2 证据等级

- `E1`：适用的法律法规、强制性工程建设规范及强制性条文；
- `E2`：现行国家、行业、地方及团体标准中适用的技术规定；
- `E3`：正式勘察、设计、试验、检测、监测和经验证工程资料；
- `E4`：论文、技术手册、厂家资料、专家经验及一般工程经验。

证据等级不是简单的质量排名。使用时必须同时核对来源类型、适用范围、时效性、试验条件和是否与具体工程相符。厂家资料不得替代设计依据；案例参数不得直接成为通用参数。

---

# 第二部分 首期成果：本体与标准词汇框架

## 8. 建模原则

1. 场景、机理、材料、工艺、设备、参数、风险、检测和证据分开建模。
2. “注浆”不是单一工艺；“充填”是工程目的或作用形式，不应与渗透、劈裂等机理混为互斥分类。
3. “牵引管”必须区分水平定向钻、导向钻进、套管内牵引等不同施工方式。
4. “内衬环隙充填”与“管外原状土体加固”分开建模。
5. “桩端/桩侧后注浆”与“既有桩基邻近土体注浆”分开建模。
6. “碎管/裂管”名称应保留来源术语，并按采用的修复工法标准确定规范术语。
7. 所有数值必须有单位、值类型、适用条件、来源和时间属性。
8. 所有规则必须能说明成立条件、排除条件和证据。
9. 同义词用于检索归一，不自动视为完全等价。
10. 不确定信息必须显式标注，不得由模型补造。

## 9. 本体顶层结构

```text
EngineeringKnowledge
├── EngineeringContext
│   ├── ConstructionScenario
│   ├── ConstructionStage
│   ├── EngineeringObject
│   ├── SpatialZone
│   ├── SoilLayer
│   ├── HydrogeologicalCondition
│   └── AdjacentSensitiveObject
├── EngineeringProblem
│   ├── Defect
│   ├── GroundFailureMode
│   ├── DeformationMode
│   └── WaterControlProblem
├── ReinforcementSolution
│   ├── ReinforcementObjective
│   ├── GroutingMechanism
│   ├── GroutingMethod
│   ├── GroutMaterial
│   ├── GroutingEquipment
│   └── ConstructionSequence
├── EngineeringControl
│   ├── GroutingParameter
│   ├── DesignConstraint
│   ├── MonitoringItem
│   ├── DetectionMethod
│   ├── AcceptanceCriterion
│   ├── EngineeringRisk
│   └── MitigationMeasure
├── Evidence
│   ├── EngineeringStandard
│   ├── StandardClause
│   ├── DesignDocument
│   ├── InvestigationReport
│   ├── TestReport
│   ├── MonitoringReport
│   ├── EngineeringCase
│   └── TechnicalLiterature
└── DecisionSupport
    ├── EngineeringRule
    ├── ApplicabilityCondition
    ├── ExclusionCondition
    ├── Alternative方案
    └── Recommendation
```

说明：`Alternative方案` 在实际数据模型中建议使用英文类名 `AlternativeSolution`，避免中英文混合类名。

## 10. 核心本体词汇表

编码采用稳定、可读、与显示名称解耦的方式。编码一经发布不因名称修改而改变；废弃编码不重新分配。

### 10.1 施工场景 `SC`

| 编码 | 标准名称 | 英文名称 | 主要子场景 |
|---|---|---|---|
| SC-EXC | 沟槽开挖施工 | Trench Excavation | 槽壁、槽底、管基、邻近设施 |
| SC-TBM | 顶管施工 | Pipe Jacking | 始发、接收、掌子面、管周、工作井 |
| SC-HDD | 水平定向钻施工 | Horizontal Directional Drilling | 导向孔、扩孔、回拖、出入土点 |
| SC-PUL | 套管内牵引敷设 | Casing Pull-in Installation | 套管、牵引头、管节、套管环隙 |
| SC-SNK | 沉井施工 | Caisson Construction | 下沉、刃脚、井壁、封底 |
| SC-SUP | 基坑支护施工 | Excavation Support | 围护、接缝、坑底、坑外影响区 |
| SC-PILE | 架空管桥桩基施工 | Pipe Bridge Pile Foundation | 成孔、成桩、桩侧、桩端、承台 |
| SC-LIN | 管道内衬修复 | Pipe Lining Rehabilitation | 内衬安装、环隙充填、端部封口 |
| SC-BUR | 碎（裂）管法修复 | Pipe Bursting Rehabilitation | 破碎扩径、牵引、工作井、接收井 |

场景定义必须包括施工方式本身，不可仅凭“牵引管”三个字推断为 HDD。若用户未说明，场景识别结果应标记为待确认或候选场景。

### 10.2 施工阶段 `ST`

| 编码 | 标准名称 | 适用说明 |
|---|---|---|
| ST-INV | 勘察与调查 | 施工前资料及现场调查 |
| ST-DES | 设计与试验 | 方案、试验段、配比试验 |
| ST-PRE | 施工前处理 | 预加固、预止水、预降水 |
| ST-CON | 主体施工 | 开挖、顶进、钻进、下沉、回拖 |
| ST-SYN | 同步处理 | 与主体施工同步实施的注浆或填充 |
| ST-POST | 施工后处理 | 补充注浆、环隙充填、脱空处理 |
| ST-ACC | 检测与验收 | 检测、评估、验收 |
| ST-OPS | 运行维护 | 运行期渗漏、沉降及缺陷治理 |

### 10.3 工程对象 `EO`

| 编码 | 标准名称 |
|---|---|
| EO-PIPE | 给水或排水管道 |
| EO-JOINT | 管道接口 |
| EO-LINER | 内衬管 |
| EO-ANNULUS | 管道与内衬之间环隙 |
| EO-VOID | 地层或结构脱空区 |
| EO-TRENCH | 沟槽 |
| EO-SHAFT | 工作井或接收井 |
| EO-CAISSON | 沉井 |
| EO-FACE | 顶管掌子面 |
| EO-PILE | 桩基 |
| EO-PILECAP | 桩承台 |
| EO-RETAIN | 支护结构 |
| EO-ROAD | 道路及路面结构 |
| EO-BUILD | 建筑物及构筑物 |
| EO-UTILITY | 邻近地下管线 |
| EO-BRIDGE | 管桥及其附属结构 |

### 10.4 空间区域 `SZ`

| 编码 | 标准名称 | 空间语义 |
|---|---|---|
| SZ-ABOVE | 管道上方土体 | 管顶以上目标区域 |
| SZ-BELOW | 管道下方土体 | 管底以下目标区域 |
| SZ-SIDE | 管道侧向土体 | 管道两侧目标区域 |
| SZ-ANNULAR | 管周环隙 | 管外壁与开挖/钻孔边界间空隙 |
| SZ-FACE | 掌子面前方土体 | 顶进方向前方区域 |
| SZ-PORTAL | 洞门及进出洞区域 | 始发、接收洞门附近 |
| SZ-WALL | 井壁外侧土体 | 工作井或沉井外围 |
| SZ-BOTTOM | 坑底/井底土体 | 底部地层 |
| SZ-PILE-SIDE | 桩侧影响区 | 桩周地层 |
| SZ-PILE-END | 桩端影响区 | 桩端持力层及邻近区域 |
| SZ-OUTSIDE | 基坑坑外影响区 | 围护结构外侧地层 |
| SZ-GROUND | 地表影响区 | 地表及浅层土体 |

空间范围不能仅由区域名称推断，实际几何边界应由设计、勘察或专项分析提供。

### 10.5 地层 `SO`

| 编码 | 标准名称 | 分类提示 |
|---|---|---|
| SO-FILL | 填土 | 应记录组成、均匀性及填筑历史 |
| SO-CLAY | 黏性土 | 记录塑性、状态及压缩性 |
| SO-SILT | 粉土 | 区分密实度、湿度及结构性 |
| SO-FSAND | 粉细砂 | 记录级配、细颗粒含量及密实度 |
| SO-MSAND | 中砂 | 记录级配、密实度及渗透性 |
| SO-CSAND | 粗砂 | 记录颗粒级配和渗透性 |
| SO-GRAVEL | 砾石土 | 记录粒径组成、充填物和架空情况 |
| SO-COBBLE | 卵石土 | 记录粒径、含量和细料充填 |
| SO-ROCK | 岩体 | 记录风化程度、完整性、裂隙 |
| SO-ORGANIC | 有机质土 | 记录有机质含量及工程性质 |
| SO-MIXED | 复合或互层地层 | 必须保留分层及空间变化 |

不得仅凭土名自动判断可注性。应优先使用颗粒级配、细颗粒含量、渗透系数、孔隙结构、地下水流动和浆液性能共同判断。

### 10.6 水文地质条件 `HY`

| 编码 | 标准名称 |
|---|---|
| HY-PHREATIC | 潜水 |
| HY-CONFINED | 承压水 |
| HY-LEAK | 越流或多层含水层联系 |
| HY-FLOW | 明显地下水流动 |
| HY-HIGH | 高地下水位 |
| HY-LOW | 低地下水位或干燥状态 |
| HY-ARTESIAN | 自流承压水 |
| HY-UNKNOWN | 水文条件未知 |

属性至少包括水位标高、测量日期、承压水头、孔隙水压力、渗透系数、流向、流速（如有）、季节变化和测试方法。

### 10.7 工程问题与病害 `DF`

| 编码 | 标准名称 |
|---|---|
| DF-SETTLE | 地表或结构沉降 |
| DF-HEAVE | 地表或结构隆起 |
| DF-BOIL | 流砂、管涌或渗透破坏 |
| DF-LEAK | 渗漏 |
| DF-VOID | 脱空或空洞 |
| DF-FACE | 掌子面失稳 |
| DF-COLLAPSE | 塌孔或塌方 |
| DF-SEEP | 集中渗流 |
| DF-PIPEMOVE | 管道位移 |
| DF-PIPEFLOAT | 管道上浮 |
| DF-LINER-VOID | 内衬环隙不密实 |
| DF-GROUNDLOSS | 地层损失 |
| DF-ADJ-DEFORM | 邻近设施变形 |

同一现场现象可能对应多个机理。Agent 应区分“观测现象”和“原因判断”，不能把地表沉降直接等同于地层损失。

### 10.8 加固目标 `OB`

| 编码 | 标准名称 |
|---|---|
| OB-STRENGTH | 提高土体强度 |
| OB-STIFFNESS | 提高土体刚度 |
| OB-WATERSTOP | 降低渗透性或止水 |
| OB-FILL | 填充空洞或环隙 |
| OB-COMPACT | 挤密或改善密实状态 |
| OB-SETTLE | 控制或补偿沉降 |
| OB-HEAVE | 控制隆起 |
| OB-FACE | 提高掌子面稳定性 |
| OB-BASE | 改善地基或坑底稳定 |
| OB-PIPE-SUPPORT | 改善管道周边支承条件 |
| OB-REPAIR | 修复局部脱空或渗漏通道 |

### 10.9 注浆机理 `GM`

| 编码 | 标准名称 | 机理边界 |
|---|---|---|
| GM-PER | 渗透注浆 | 浆液进入孔隙，原则上不以明显破坏土骨架为主要机制 |
| GM-FRA | 劈裂注浆 | 浆液压力使土体产生裂隙或沿弱面扩展 |
| GM-COM | 压密注浆 | 低流动性浆体形成浆泡并挤密周围土体 |
| GM-JET | 高压喷射切削搅拌 | 射流切削、混合土体并形成固结体 |
| GM-FIL | 空隙充填 | 填充已有空洞、环隙或脱空空间 |
| GM-MIX | 原位混合固化 | 固化材料与原位土体混合形成改良体 |

注：化学浆液属于材料体系分类，不应单独作为与渗透、劈裂、压密并列的唯一机理。化学浆液可通过不同方式注入并产生不同作用。

### 10.10 注浆工艺 `GP`

| 编码 | 标准名称 |
|---|---|
| GP-DRILL | 钻孔注浆 |
| GP-SECTION | 分段注浆 |
| GP-ADVANCE | 前进式注浆 |
| GP-RETREAT | 后退式注浆 |
| GP-SLEEVE | 袖阀管注浆 |
| GP-PIPE | 花管注浆 |
| GP-PACKER | 孔口封闭/栓塞注浆 |
| GP-STATIC | 静压注浆 |
| GP-JET | 高压喷射注浆 |
| GP-ANNULAR | 管周或内衬环隙注浆 |
| GP-COMP | 补偿注浆 |
| GP-PRE | 超前预注浆 |
| GP-POST | 施工后补充注浆 |

工艺分类允许组合。例如某工程可以采用“袖阀管 + 分段 + 后退式”施工。数据模型需分别记录设备布置、注浆顺序、分段方式和注浆机理。

### 10.11 浆液材料 `GR`

| 编码 | 标准名称 |
|---|---|
| GR-CEMENT | 普通水泥浆 |
| GR-MICROCEMENT | 超细水泥浆 |
| GR-CEMENT-SILICATE | 水泥-水玻璃双液浆 |
| GR-CLAY | 黏土浆液 |
| GR-BENTONITE | 膨润土浆液 |
| GR-ACRYLATE | 丙烯酸盐类浆液 |
| GR-POLYURETHANE | 聚氨酯类浆液 |
| GR-SILICATE | 水玻璃类浆液 |
| GR-COMPOSITE | 其他复合浆液 |

材料节点必须关联产品/配方来源、组分、环境安全资料、黏度、凝胶时间、泌水率、结石率、强度、抗渗性、耐久性和适用温度等属性。不同厂商产品不得仅凭同类名称视为性能相同。

### 10.12 风险 `RK`

| 编码 | 标准名称 |
|---|---|
| RK-SETTLE | 地表或结构沉降 |
| RK-HEAVE | 地表或结构隆起 |
| RK-PIPEMOVE | 邻近管线位移 |
| RK-PIPEFLOAT | 管道上浮 |
| RK-PIPEDEFORM | 管道变形或损伤 |
| RK-BLOWOUT | 冒浆或地表冒浆 |
| RK-LOSS | 跑浆或浆液流失 |
| RK-CONNECT | 串浆 |
| RK-FRACTURE | 非预期劈裂扩展 |
| RK-WATERPOLL | 地下水或土壤污染 |
| RK-UNEVEN | 加固不均匀 |
| RK-CAISSON | 沉井偏斜或下沉受阻 |
| RK-FACE | 掌子面异常或失稳 |
| RK-STRUCT | 邻近结构损伤 |

每个风险必须具有触发条件、机理、影响对象、可观测指标、预防措施、响应措施和解除条件。

## 11. 属性标准

### 11.1 通用属性

每个节点建议具有：

| 属性 | 类型 | 必填 | 说明 |
|---|---|---|---|
| id | string | 是 | 全局唯一编码 |
| name_zh | string | 是 | 标准中文名称 |
| name_en | string | 否 | 英文名称 |
| ontology_class | string | 是 | 所属本体类 |
| definition | string | 是 | 概念定义 |
| aliases | string[] | 否 | 同义词、简称、历史名称 |
| tags | string[] | 否 | 检索标签 |
| status | enum | 是 | 知识状态 |
| version | string | 是 | 版本 |
| created_at | datetime | 是 | 创建时间 |
| updated_at | datetime | 是 | 更新时间 |
| owner | string | 否 | 维护责任人/专业 |
| source_refs | string[] | 视情况 | 证据编号 |

### 11.2 参数属性

参数不得只存一个数值。统一采用以下结构：

| 属性 | 说明 |
|---|---|
| parameter_id | 参数编码 |
| parameter_name | 参数名称 |
| symbol | 符号 |
| value | 数值或文本 |
| value_type | 单值、区间、枚举、公式、文本 |
| unit | 单位 |
| value_role | 规范限值、设计值、试验值、现场值、预警值、经验值 |
| lower_bound / upper_bound | 有上下限时填写 |
| condition | 成立条件 |
| method | 测定或计算方法 |
| source_ref | 来源证据 |
| applicability | 适用场景和地层 |
| uncertainty | 不确定性说明 |
| valid_time | 有效时间或版本区间 |

推荐采用国际单位制或工程常用单位，并在导入时进行单位校验。压力必须区分表压与绝对压力；地下水压力必须明确基准面和测点标高。

### 11.3 地层参数

至少支持：

- 土类及土层编号；
- 层顶、层底标高及厚度；
- 天然含水率；
- 天然重度；
- 孔隙比；
- 液限、塑限、塑性指数；
- 颗粒级配及细颗粒含量；
- 渗透系数；
- 黏聚力；
- 内摩擦角；
- 压缩模量或压缩系数；
- 标准贯入、静力触探等原位测试指标；
- 地下水位和承压水头；
- 取样深度、试验方法、试验日期和数据来源。

地层参数必须保留勘察项目和土层编号，禁止把同一项目不同土层的数据合并为一个“典型值”。

### 11.4 注浆参数词汇

| 参数编码 | 参数名称 | 符号 | 单位/数据形式 |
|---|---|---|---|
| PA-PRESS | 注浆压力 | P | MPa |
| PA-FLOW | 注浆流量 | Q | L/min |
| PA-VOLUME | 单孔注浆量 | V | L 或 m³ |
| PA-SPACING | 注浆孔距 | S | m |
| PA-ROWSPACE | 排距 | R | m |
| PA-DEPTH | 注浆深度 | H | m |
| PA-SEGMENT | 注浆段长 | L | m |
| PA-WCRATIO | 水灰比 | W/C | 质量比 |
| PA-VISCOSITY | 浆液黏度 | μ | mPa·s |
| PA-GELTIME | 凝胶时间 | Tg | s 或 min |
| PA-STOPPRESS | 终止压力 | Pe | MPa |
| PA-STOPVOLUME | 终止注浆量 | Ve | L 或 m³ |
| PA-RETURN | 回浆/返浆状态 | - | 枚举/描述 |
| PA-LIFT | 分段提升距离 | - | mm 或 m |

注浆压力应进一步记录压力测点位置、管路损失修正、表压/绝对压力、静水压力、埋深及控制对象。不同测点压力不可直接比较。

## 12. 关系字典

| 关系编码 | 关系名称 | 英文关系 | 主语类型 | 宾语类型 |
|---|---|---|---|---|
| R-ISA | 属于 | IS_A | 任意本体 | 上位本体 |
| R-PART | 包含组成 | HAS_PART | 工程对象 | 组成对象 |
| R-OCCUR | 发生于 | OCCURS_IN | 问题/施工事件 | 场景/空间 |
| R-STAGE | 发生阶段 | OCCURS_AT_STAGE | 事件/措施 | 施工阶段 |
| R-ACT | 作用于 | ACTS_ON | 工艺/措施 | 工程对象/地层 |
| R-LOC | 位于 | LOCATED_IN | 工程对象/措施 | 空间区域 |
| R-APPLY | 适用于 | APPLICABLE_TO | 工艺/材料/规则 | 场景/条件 |
| R-EXCLUDE | 不适用于 | NOT_APPLICABLE_TO | 工艺/材料 | 条件/场景 |
| R-MECH | 采用机理 | USES_MECHANISM | 工艺 | 注浆机理 |
| R-MAT | 使用材料 | USES_MATERIAL | 工艺 | 材料 |
| R-EQUIP | 使用设备 | USES_EQUIPMENT | 工艺 | 设备 |
| R-GOAL | 实现目标 | ACHIEVES | 措施/工艺 | 加固目标 |
| R-PARAM | 需要参数 | REQUIRES_PARAMETER | 工艺/规则 | 参数 |
| R-COND | 受条件约束 | CONSTRAINED_BY | 工艺/规则 | 地层/水文/结构条件 |
| R-CAUSE | 可能导致 | MAY_CAUSE | 工艺/事件 | 风险/问题 |
| R-MITIGATE | 控制措施 | MITIGATED_BY | 风险 | 控制措施 |
| R-MONITOR | 监测对象 | MONITORED_BY | 风险/目标 | 监测项目 |
| R-VERIFY | 验证方法 | VERIFIED_BY | 目标/质量特性 | 检测方法 |
| R-ACCEPT | 验收依据 | ACCEPTED_BY | 工程成果 | 验收标准/条款 |
| R-REF | 引用依据 | REFERENCES | 规则/知识 | 标准/证据 |
| R-SUPPORT | 证据支持 | SUPPORTED_BY | 结论/规则 | 证据 |
| R-PRE | 前置依赖 | REQUIRES_PRECONDITION | 措施/工序 | 前置条件 |
| R-NEXT | 先于 | PRECEDES | 工序/措施 | 工序/措施 |
| R-ALT | 替代方案 | ALTERNATIVE_TO | 方案 | 方案 |
| R-CONFLICT | 冲突于 | CONFLICTS_WITH | 工艺/规则 | 工艺/规则 |
| R-INSTANCE | 实例化 | HAS_INSTANCE | 类/概念 | 案例/实例 |

### 12.1 关系属性

所有工程关键关系应支持：

- `relation_id`：唯一编号；
- `condition`：成立条件；
- `scope`：适用范围；
- `validity`：valid、conditional、invalid、unknown；
- `evidence_refs`：证据编号；
- `review_status`：审核状态；
- `confidence`：知识可信度评价，非工程成功概率；
- `valid_from`、`valid_to`：有效时间；
- `version`：关系版本。

## 13. 标签体系

标签仅用于筛选、召回和交叉检索，不代替本体类型。

| 标签维度 | 标签示例 |
|---|---|
| 场景 | `SCENE:顶管`、`SCENE:沉井` |
| 阶段 | `STAGE:施工前`、`STAGE:施工中` |
| 地层 | `SOIL:粉细砂`、`SOIL:填土` |
| 水文 | `HYDRO:承压水`、`HYDRO:动水` |
| 目标 | `GOAL:止水`、`GOAL:填充` |
| 机理 | `MECH:渗透`、`MECH:压密` |
| 位置 | `ZONE:掌子面`、`ZONE:管周` |
| 风险 | `RISK:沉降敏感`、`RISK:隆起敏感` |
| 证据 | `EVIDENCE:规范`、`EVIDENCE:试验` |
| 状态 | `STATUS:已审核`、`STATUS:待核实` |

标签命名采用 `维度:标准值`，避免同一个词在不同维度含义混淆。

## 14. 证据与规范本体

### 14.1 证据对象

证据统一采用 `Evidence` 上位类，至少包含：

- `evidence_id`
- `evidence_type`
- `title`
- `issuer_or_author`
- `document_number`
- `edition`
- `publication_date`
- `effective_date`
- `expiry_or_repeal_date`
- `jurisdiction`
- `source_location`
- `page_or_clause`
- `original_excerpt`
- `interpretation`
- `applicability_scope`
- `evidence_level`
- `review_status`

### 14.2 规范条文

规范必须拆成“标准—条款—要求—适用对象”的关系：

```text
EngineeringStandard
  └── HAS_PART → StandardClause
        ├── HAS_REQUIREMENT → Requirement
        ├── APPLICABLE_TO → ConstructionScenario
        ├── CONSTRAINED_BY → EngineeringObject
        └── SUPPORTED_BY → SourceDocument
```

强制属性不能只用一个布尔值表达。至少区分：
- 标准性质；
- 条文属性；
- 是否属于强制性条文；
- 是否被其他强制性规范覆盖；
- 当前有效状态；
- 适用工程范围。

标准状态应由正式发布渠道核验，并记录核验日期。未经核验的标准标记为 `status=unverified`，不得作为现行强制依据。

## 15. 工程规则模型

规则采用“触发条件—判定—动作—约束—证据”结构。

```json
{
  "rule_id": "RL-TOP-FACE-001",
  "name": "顶管掌子面涌砂场景识别",
  "rule_type": "scenario_diagnosis",
  "if": [
    {"field": "scenario", "operator": "=", "value": "SC-TBM"},
    {"field": "observed_problem", "operator": "contains", "value": "涌砂"}
  ],
  "then": [
    {"action": "retrieve", "target": "掌子面稳定、地下水渗流、地层损失知识"},
    {"action": "require_check", "target": "地下水压力、土层级配、掌子面支护状态"}
  ],
  "constraints": [
    "不得仅凭涌砂现象直接确定注浆材料和压力",
    "应区分掌子面失稳、地下水渗流破坏和管周地层损失"
  ],
  "evidence_refs": [],
  "status": "draft"
}
```

规则类型至少包括：

- 场景识别规则；
- 问题诊断规则；
- 工艺适用性规则；
- 排除规则；
- 参数约束规则；
- 工序依赖规则；
- 风险预警规则；
- 停工/停注规则；
- 质量验证规则；
- 证据引用规则。

规则的 `then` 不应直接包含未经证实的固定参数。需要计算时，应调用有输入校验、单位校验和适用范围说明的计算模块。

## 16. 典型知识链样例

### 16.1 顶管掌子面涌砂

```text
SC-TBM 顶管施工
  → OCCURS_IN → SZ-FACE 掌子面区域
  → HAS_PROBLEM → DF-BOIL 流砂/管涌
  → OCCURS_IN → SO-FSAND 粉细砂（待勘察确认）
  → CONSTRAINED_BY → HY-CONFINED 承压水（如现场存在）
  → MAY_CAUSE → RK-FACE 掌子面失稳
  → ACHIEVES → OB-FACE 提高掌子面稳定性
  → RETRIEVE → 候选地层处理及止水方案
  → CHECK → 可注性、地下水流动、注浆影响范围、压力边界
  → VERIFIED_BY → 监测、检查及适用检测方法
```

### 16.2 内衬环隙充填

```text
SC-LIN 管道内衬修复
  → ACTS_ON → EO-ANNULUS 环隙
  → HAS_PROBLEM → DF-LINER-VOID 环隙不密实
  → ACHIEVES → OB-FILL 环隙填充
  → USES_MECHANISM → GM-FIL 空隙充填
  → USES_MATERIAL → 经设计选定的填充浆液
  → CONSTRAINED_BY → 内衬抗压能力、端部封堵、排气路径
  → MAY_CAUSE → RK-PIPEFLOAT 管道上浮
  → MAY_CAUSE → RK-PIPEDEFORM 管道变形
  → VERIFIED_BY → 充填记录及适用的检测方法
```

### 16.3 裂管法邻近管线变形风险

```text
SC-BUR 碎（裂）管法
  → OCCURS_AT_STAGE → ST-CON 主体施工
  → ACTS_ON → 周围土体
  → MAY_CAUSE → 地层挤土和位移
  → AFFECTS → EO-UTILITY 邻近地下管线
  → MAY_CAUSE → RK-PIPEMOVE 邻近管线位移
  → MONITORED_BY → 管线沉降、水平位移及相关监测
  → MITIGATED_BY → 经分析确定的施工控制或预处理措施
```

## 17. 数据文件组织建议

```text
DWG-KG/
├── 00_Project/
│   ├── Project_Charter.md
│   ├── Scope_and_WBS.md
│   └── Governance.md
├── 01_Ontology/
│   ├── Ontology_Overview.md
│   ├── Class_Dictionary.csv
│   ├── Property_Dictionary.csv
│   └── Relation_Dictionary.csv
├── 02_Vocabulary/
│   ├── Scenario.csv
│   ├── Construction_Stage.csv
│   ├── Engineering_Object.csv
│   ├── Spatial_Zone.csv
│   ├── Soil.csv
│   ├── Hydrogeology.csv
│   ├── Defect.csv
│   ├── Grouting_Mechanism.csv
│   ├── Grouting_Method.csv
│   ├── Grout_Material.csv
│   └── Risk.csv
├── 03_Rules/
│   ├── Applicability_Rules.json
│   ├── Exclusion_Rules.json
│   ├── Parameter_Rules.json
│   └── Risk_Rules.json
├── 04_Evidence/
│   ├── Standards/
│   ├── Test_Reports/
│   ├── Engineering_Cases/
│   └── Literature/
├── 05_Schemas/
│   ├── Node.schema.json
│   ├── Relation.schema.json
│   ├── Parameter.schema.json
│   └── Evidence.schema.json
├── 06_Agent/
│   ├── Query_Templates.md
│   ├── Output_Specification.md
│   └── Evaluation_Set.json
└── 07_ChangeLog/
    └── CHANGELOG.md
```

## 18. 首轮验收测试题

本体和词汇标准至少应通过以下测试：

1. 用户说“顶管砂层涌砂”，能否识别顶管场景、掌子面区域、砂层和涌砂问题？
2. 用户说“牵引管”，能否识别其施工方式不明确，而不是直接假定 HDD？
3. 用户说“内衬注浆”，能否区分环隙充填与管外土体加固？
4. 用户说“桩基注浆”，能否区分桩端/桩侧后注浆与邻近地层加固？
5. 用户说“注浆压力取 0.5 MPa”，能否追问压力测点、埋深、地下水和依据，而不将其当作通用值？
6. 用户说“粉细砂适合渗透注浆吗”，能否要求级配、细颗粒含量、渗透性及浆液性能等信息？
7. 用户要求“按规范给出参数”，能否区分规范明确规定、设计计算、试验确定和案例参考？
8. 用户描述“注浆后地表隆起”，能否关联注浆压力、注浆量、扩散范围和监测记录，并提出安全响应？
9. 用户描述“沉井下沉困难”，能否识别注浆可能改变井壁摩阻或刃脚附近土体状态，避免盲目建议井外注浆？
10. 用户描述“裂管法施工邻近燃气管线”，能否优先识别敏感设施和变形风险，不直接推荐补偿注浆？

## 19. 本版本未完成项与下一轮工作

本版本完成了项目框架、顶层本体、核心术语、关系字典、属性原则和典型知识链。以下内容仍需在后续版本补全：

1. 八大施工场景的三级/四级子场景及场景卡片；
2. 地层分类与工程勘察参数之间的标准映射；
3. 注浆材料性能指标及试验方法词汇；
4. 注浆工艺的适用性、排除条件和对比矩阵；
5. 参数的定义、单位、测点、计算方法和来源模板；
6. 风险—征兆—监测—预警—停注—应急的完整链条；
7. 规范条款原文及现行状态核验；
8. 可导入 Neo4j 的节点、关系 CSV 和 JSON Schema；
9. Agent 查询 API、规则执行接口和答案引用格式；
10. 专业人员评审及版本发布。

---

# 第三部分 项目执行约定

## 20. 后续推进顺序

建议按以下顺序连续推进，不在本体未稳定时提前堆积案例：

**下一成果 D02：八大施工场景分解与场景知识卡 V0.1**

每个场景按统一模板编制：

- 场景定义及边界；
- 施工阶段；
- 工程对象；
- 空间区域；
- 地层及水文条件；
- 典型问题及形成机理；
- 加固目标；
- 可选注浆机理和工艺；
- 不适用条件；
- 关键参数及其确定方法；
- 风险和监测；
- 检测验收；
- 规范及证据需求；
- Agent 场景识别规则。

**再下一成果 D03：注浆工艺适用性矩阵 V0.1**

围绕地层、地下水、目标、空间约束和施工阶段，对渗透、劈裂、压密、高压喷射、充填及原位混合固化等方式建立适用、条件适用、不推荐和待试验四类判断。

## 21. 版本发布原则

- `V0.x`：讨论和试运行版本；
- `V1.0`：经专业审核、数据结构稳定的首个正式版本；
- 小版本更新：新增词汇、属性或规则，不改变既有编码语义；
- 大版本更新：本体层级、关系语义或核心数据结构发生变化；
- 废弃术语保留映射，不删除历史数据；
- 任何工程规则变更必须记录变更原因、审核人、证据和影响范围。

**当前结论：本文件是项目启动基线和本体框架首稿，不是最终行业标准。下一步应优先完成八大场景的分层拆解，再据此校验本体是否覆盖真实工程问题。**
