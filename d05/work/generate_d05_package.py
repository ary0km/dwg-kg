# -*- coding: utf-8 -*-
from __future__ import annotations
import csv, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from d05_data import (
    ALLOWED_GRADES, ALLOWED_STATUS, COND_EXPR, MATRIX, MECHANISMS, NODE_CLASSES,
    PARAMETERS, PKG_VERSION, REL_DICT, RULES, SAFETY, SCENES, STAGES, STATUS, SUBSCENES, TODAY,
)
ROOT = Path(__file__).resolve().parents[1] / "package"

def write_csv(path, headers, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f); w.writerow(headers); w.writerows(rows)

def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + chr(10), encoding='utf-8')

def grade_base(g):
    return g.rstrip('*')

def build_nodes():
    write_csv(ROOT/'02_vocabulary'/'Scene.csv',
        ['code','name_zh','description','node_label','knowledge_status','source_doc','export_date'],
        [[c,n,d,'Scene',STATUS,'D02 V0.2',TODAY] for c,n,d in SCENES])
    write_csv(ROOT/'02_vocabulary'/'SubScene.csv',
        ['code','parent_scene','name_zh','main_object','node_label','knowledge_status','source_doc','export_date'],
        [[c,p,n,o,'SubScene',STATUS,'D02 V0.2',TODAY] for c,p,n,o in SUBSCENES])
    write_csv(ROOT/'02_vocabulary'/'GroutingMechanism.csv',
        ['code','name_zh','feature','node_label','knowledge_status','source_doc','export_date'],
        [[c,n,f,'GroutingMechanism',STATUS,'D01/D03',TODAY] for c,n,f in MECHANISMS])
    write_csv(ROOT/'02_vocabulary'/'Parameter.csv',
        ['code','name_zh','symbol','unit','notes','node_label','knowledge_status','source_doc','export_date','value_slot'],
        [[c,n,s,u,note,'Parameter',STATUS,'D04 V0.3 / D01 11.4',TODAY,'待项目条件/试验确定'] for c,n,s,u,note in PARAMETERS])
    write_csv(ROOT/'02_vocabulary'/'ConstructionStage.csv',
        ['code','name_zh','node_label','knowledge_status','source_doc','export_date'],
        [[c,n,'ConstructionStage',STATUS,'D02',TODAY] for c,n in STAGES])
    write_csv(ROOT/'03_rules'/'Safety_Boundary.csv',
        ['code','title','statement','mapped_rules','node_label','knowledge_status','source_doc','export_date'],
        [[c,t,text,maps,'SafetyBoundary',st,'D04 V0.3 / handover s6',TODAY] for c,t,text,st,maps in SAFETY])
    rule_rows=[]
    for rid,title,cat,pid,unit,mp,st in RULES:
        rule_rows.append([rid,title,cat,pid,unit,mp,'Rule','待核验','无','待项目条件/试验确定','U',st,'D04 V0.3',TODAY])
    for code,title,text,st,maps in SAFETY:
        rule_rows.append([code,title,'safety_boundary','','','','Rule','待核验','无','不适用(路径规则)','U',st,'D04 V0.3',TODAY])
    write_csv(ROOT/'03_rules'/'Parameter_Rules.csv',
        ['rule_id','title','category','parameter_id','unit','measure_point','node_label','evidence_level','source_class','value_slot','applicability','knowledge_status','source_doc','export_date'],
        rule_rows)
    write_csv(ROOT/'04_evidence'/'Evidence.csv',
        ['evidence_id','evidence_type','title','document_number','edition','jurisdiction','page_or_clause','evidence_level','review_status','notes','source_doc','export_date'],
        [['EV-PLACEHOLDER-UNVERIFIED','standard_unverified','规范条文待核验占位','','','','','待核验','draft','D05不编造规范条款号','D01 14',TODAY]])
    write_csv(ROOT/'01_ontology'/'Class_Dictionary.csv',
        ['class_id','name_zh','description','knowledge_status','source_doc'],
        [[c,n,d,STATUS,'D01/D03'] for c,n,d in NODE_CLASSES])
    write_csv(ROOT/'01_ontology'/'Relation_Dictionary.csv',
        ['relation_code','name_zh','neo4j_type','domain','range'], [list(r) for r in REL_DICT])
    write_csv(ROOT/'01_ontology'/'Property_Dictionary.csv',
        ['property','applies_to','type','required','description'],
        [
            ['code','Node','string','yes','唯一编码'],
            ['name_zh','Node','string','yes','中文名称'],
            ['knowledge_status','Node/Relation','enum','yes','draft/reviewing/approved/...'],
            ['grade','CANDIDATE_MECHANISM','enum','yes','A/B/C/D/N/U'],
            ['condition_expression','CANDIDATE_MECHANISM','string','no','成立条件'],
            ['scope','CANDIDATE_MECHANISM','string','no','适用范围'],
            ['evidence_refs','Relation','string','no','证据编号列表'],
            ['uncertainty','Relation','string','no','不确定性说明'],
            ['reviewed_by','Relation','string','no','审核人'],
            ['valid_from','Relation','date','no','生效日期'],
            ['supersedes','Relation','string','no','被替代关系'],
            ['unit','Parameter/Rule','string','conditional','单位'],
            ['measure_point','Parameter/Rule','string','conditional','压力测点'],
            ['value_slot','Parameter/Rule','string','yes','待项目条件/试验确定'],
        ])

def build_relationships():
    has_sub=[]
    for code,parent,name,obj in SUBSCENES:
        has_sub.append(['REL-HAS-SUB-'+code, parent, code, 'HAS_SUBSCENE', '', 'D02正式子类', '', STATUS, '正式子类归属', '', '', TODAY, '', '0.1'])
    write_csv(ROOT/'06_neo4j'/'relationships'/'HAS_SUBSCENE.csv',
        ['relation_id',':START_ID',':END_ID',':TYPE','condition_expression','scope','evidence_refs','knowledge_status','uncertainty','reviewed_by','valid_from','valid_to','supersedes','version'],
        has_sub)
    mech_codes=[m[0] for m in MECHANISMS]
    cand=[]
    for sub,tup in MATRIX.items():
        grades=tup[:6]; note=tup[6]; is_u_row=tup[7]
        for i,gm in enumerate(mech_codes):
            g=grades[i]
            rid='REL-APP-%s-%s'%(sub,gm)
            cond=COND_EXPR.get((sub,gm), '')
            scope='D03矩阵初筛；子类=%s；机理=%s'%(sub,gm)
            uncertainty=note
            if is_u_row:
                uncertainty='D03 V0.3 补行仍为 U，未新定级；'+note
            cand.append([rid, sub, gm, 'CANDIDATE_MECHANISM', g, cond, scope, '', 'draft', uncertainty, '', TODAY, '', '', '0.1', 'E4/expert_rule_pending'])
    write_csv(ROOT/'06_neo4j'/'relationships'/'CANDIDATE_MECHANISM.csv',
        ['relation_id',':START_ID',':END_ID',':TYPE','grade','condition_expression','scope','evidence_refs','knowledge_status','uncertainty','reviewed_by','valid_from','valid_to','supersedes','version','evidence_class'],
        cand)
    jsonl_path=ROOT/'03_rules'/'Applicability_Edges.jsonl'
    jsonl_path.parent.mkdir(parents=True, exist_ok=True)
    with jsonl_path.open('w', encoding='utf-8') as f:
        for row in cand:
            obj={
                'relation_id': row[0], 'from': row[1], 'to': row[2], 'type': 'CANDIDATE_MECHANISM',
                'grade': row[4], 'condition_expression': row[5], 'scope': row[6], 'evidence_refs': [],
                'knowledge_status': row[8], 'uncertainty': row[9], 'reviewed_by': None,
                'valid_from': row[11], 'supersedes': None, 'version': row[14], 'evidence_class': row[15],
            }
            f.write(json.dumps(obj, ensure_ascii=False)+chr(10))
    mapping={
        'PR-SCEN-HDD-001':'RB-SAFE-01','PR-SCEN-TBM-001':'RB-SAFE-01','PR-SCEN-TBM-002':'RB-SAFE-02',
        'PR-SCEN-PUL-001':'RB-SAFE-03','PR-SCEN-SNK-001':'RB-SAFE-04','PR-SCEN-SUP-001':'RB-SAFE-05',
        'PR-SCEN-PILE-001':'RB-SAFE-06','PR-SCEN-LIN-001':'RB-SAFE-07','PR-SCEN-BUR-001':'RB-SAFE-08',
        'PR-PRES-001':'RB-SAFE-09','PR-PRES-002':'RB-SAFE-09','PR-PRES-003':'RB-SAFE-09',
        'PR-TERM-001':'RB-SAFE-10','PR-MAT-ENV-001':'RB-SAFE-11','PR-GATE-001':'RB-SAFE-12',
    }
    enf=[]
    for pr,rb in mapping.items():
        enf.append(['REL-ENF-%s-%s'%(pr,rb), pr, rb, 'ENFORCES', '', 'D04映射', '', 'draft', '规则落实安全边界', '', TODAY, '', '', '0.1'])
    write_csv(ROOT/'06_neo4j'/'relationships'/'ENFORCES.csv',
        ['relation_id',':START_ID',':END_ID',':TYPE','condition_expression','scope','evidence_refs','knowledge_status','uncertainty','reviewed_by','valid_from','valid_to','supersedes','version'],
        enf)
    req=[]
    for rid,title,cat,pid,unit,mp,st in RULES:
        if pid:
            req.append(['REL-PARAM-%s-%s'%(rid,pid), rid, pid, 'REQUIRES_PARAMETER', '', 'D04 parameter_id', '', st, '', '', TODAY, '', '', '0.1'])
    write_csv(ROOT/'06_neo4j'/'relationships'/'REQUIRES_PARAMETER.csv',
        ['relation_id',':START_ID',':END_ID',':TYPE','condition_expression','scope','evidence_refs','knowledge_status','uncertainty','reviewed_by','valid_from','valid_to','supersedes','version'],
        req)
    return len(has_sub), len(cand), len(enf), len(req)

def build_neo4j_nodes():
    write_csv(ROOT/'06_neo4j'/'nodes'/'Scene.csv', ['code:ID',':LABEL','name_zh','description','knowledge_status'], [[c,'Scene',n,d,STATUS] for c,n,d in SCENES])
    write_csv(ROOT/'06_neo4j'/'nodes'/'SubScene.csv', ['code:ID',':LABEL','parent_scene','name_zh','main_object','knowledge_status'], [[c,'SubScene',p,n,o,STATUS] for c,p,n,o in SUBSCENES])
    write_csv(ROOT/'06_neo4j'/'nodes'/'GroutingMechanism.csv', ['code:ID',':LABEL','name_zh','feature','knowledge_status'], [[c,'GroutingMechanism',n,f,STATUS] for c,n,f in MECHANISMS])
    write_csv(ROOT/'06_neo4j'/'nodes'/'Parameter.csv', ['code:ID',':LABEL','name_zh','symbol','unit','notes','knowledge_status','value_slot'], [[c,'Parameter',n,s,u,note,STATUS,'待项目条件/试验确定'] for c,n,s,u,note in PARAMETERS])
    write_csv(ROOT/'06_neo4j'/'nodes'/'ConstructionStage.csv', ['code:ID',':LABEL','name_zh','knowledge_status'], [[c,'ConstructionStage',n,STATUS] for c,n in STAGES])
    write_csv(ROOT/'06_neo4j'/'nodes'/'SafetyBoundary.csv', ['code:ID',':LABEL','title','statement','knowledge_status'], [[c,'SafetyBoundary',t,text,st] for c,t,text,st,_ in SAFETY])
    rule_rows=[[rid,'Rule',title,cat,pid,unit,mp,st] for rid,title,cat,pid,unit,mp,st in RULES]
    rule_rows += [[c,'Rule',t,'safety_boundary','','','',st] for c,t,text,st,_ in SAFETY]
    write_csv(ROOT/'06_neo4j'/'nodes'/'Rule.csv', ['code:ID',':LABEL','title','category','parameter_id','unit','measure_point','knowledge_status'], rule_rows)
    write_csv(ROOT/'06_neo4j'/'nodes'/'Evidence.csv', ['code:ID',':LABEL','evidence_type','title','review_status','evidence_level'], [['EV-PLACEHOLDER-UNVERIFIED','Evidence','standard_unverified','规范条文待核验占位','draft','待核验']])

def build_schemas():
    statuses=sorted(ALLOWED_STATUS)
    write_json(ROOT/'05_schemas'/'Node.schema.json', {
        '$schema':'https://json-schema.org/draft/2020-12/schema',
        '$id':'https://local.dwg-kg/schemas/Node.schema.json',
        'title':'DWG-KG Node','type':'object',
        'required':['code','node_label','knowledge_status'],
        'properties':{
            'code':{'type':'string','minLength':2},
            'node_label':{'type':'string'},
            'name_zh':{'type':'string'},
            'knowledge_status':{'type':'string','enum':statuses},
            'unit':{'type':'string'},
            'value_slot':{'type':'string'},
            'measure_point':{'type':'string'},
        },
        'additionalProperties': True,
    })
    write_json(ROOT/'05_schemas'/'Relation.schema.json', {
        '$schema':'https://json-schema.org/draft/2020-12/schema',
        '$id':'https://local.dwg-kg/schemas/Relation.schema.json',
        'title':'DWG-KG Relation','type':'object',
        'required':['relation_id','from','to','type','knowledge_status'],
        'properties':{
            'relation_id':{'type':'string'},'from':{'type':'string'},'to':{'type':'string'},
            'type':{'type':'string'},
            'knowledge_status':{'type':'string','enum':statuses},
            'condition_expression':{'type':['string','null']},
            'scope':{'type':['string','null']},
            'evidence_refs':{'type':'array','items':{'type':'string'}},
            'uncertainty':{'type':['string','null']},
            'reviewed_by':{'type':['string','null']},
            'valid_from':{'type':['string','null']},
            'supersedes':{'type':['string','null']},
            'version':{'type':'string'},
        },
        'additionalProperties': True,
    })
    write_json(ROOT/'05_schemas'/'ApplicabilityEdge.schema.json', {
        '$schema':'https://json-schema.org/draft/2020-12/schema',
        '$id':'https://local.dwg-kg/schemas/ApplicabilityEdge.schema.json',
        'title':'DWG-KG Applicability Edge','type':'object',
        'required':['relation_id','from','to','type','grade','condition_expression','scope','evidence_refs','knowledge_status','uncertainty','reviewed_by','valid_from','supersedes'],
        'properties':{
            'type':{'const':'CANDIDATE_MECHANISM'},
            'grade':{'type':'string','pattern':'^(A|B|C|D|N|U)\\*?$'},
            'condition_expression':{'type':'string'},
            'scope':{'type':'string'},
            'evidence_refs':{'type':'array','items':{'type':'string'}},
            'knowledge_status':{'type':'string','enum':statuses},
            'uncertainty':{'type':'string'},
            'reviewed_by':{'type':['string','null']},
            'valid_from':{'type':['string','null']},
            'supersedes':{'type':['string','null']},
        },
        'additionalProperties': True,
    })
    write_json(ROOT/'05_schemas'/'Rule.schema.json', {
        '$schema':'https://json-schema.org/draft/2020-12/schema',
        '$id':'https://local.dwg-kg/schemas/Rule.schema.json',
        'title':'DWG-KG Rule','type':'object',
        'required':['rule_id','title','category','knowledge_status','value_slot'],
        'properties':{
            'rule_id':{'type':'string'},'title':{'type':'string'},'category':{'type':'string'},
            'parameter_id':{'type':'string'},'unit':{'type':'string'},'measure_point':{'type':'string'},
            'evidence_level':{'type':'string'},'source_class':{'type':'string'},
            'value_slot':{'type':'string'},
            'applicability':{'type':'string','pattern':'^(A|B|C|D|N|U)$'},
            'knowledge_status':{'type':'string','enum':statuses},
        },
        'additionalProperties': True,
    })
    write_json(ROOT/'05_schemas'/'Parameter.schema.json', {
        '$schema':'https://json-schema.org/draft/2020-12/schema',
        '$id':'https://local.dwg-kg/schemas/Parameter.schema.json',
        'title':'DWG-KG Parameter','type':'object',
        'required':['code','name_zh','unit','value_slot','knowledge_status'],
        'properties':{
            'code':{'type':'string','pattern':'^PA-'},
            'name_zh':{'type':'string'},'symbol':{'type':'string'},'unit':{'type':'string'},
            'value_slot':{'type':'string'},
            'knowledge_status':{'type':'string','enum':statuses},
        },
    })
    write_json(ROOT/'05_schemas'/'Evidence.schema.json', {
        '$schema':'https://json-schema.org/draft/2020-12/schema',
        '$id':'https://local.dwg-kg/schemas/Evidence.schema.json',
        'title':'DWG-KG Evidence','type':'object',
        'required':['evidence_id','evidence_type','review_status'],
        'properties':{
            'evidence_id':{'type':'string'},'evidence_type':{'type':'string'},
            'document_number':{'type':'string'},'page_or_clause':{'type':'string'},
            'evidence_level':{'type':'string'},
            'review_status':{'type':'string','enum':statuses},
        },
        'additionalProperties': True,
    })

def build_import_cypher():
    lines = [
        '// DWG-KG D05 V0.1 Neo4j import helper (manual / local)',
        '// NOT executed in D05 generation environment (no Neo4j present).',
        '// Do not claim import success unless queries actually run.',
        '',
        'CREATE CONSTRAINT scene_code IF NOT EXISTS FOR (n:Scene) REQUIRE n.code IS UNIQUE;',
        'CREATE CONSTRAINT subscene_code IF NOT EXISTS FOR (n:SubScene) REQUIRE n.code IS UNIQUE;',
        'CREATE CONSTRAINT mech_code IF NOT EXISTS FOR (n:GroutingMechanism) REQUIRE n.code IS UNIQUE;',
        'CREATE CONSTRAINT param_code IF NOT EXISTS FOR (n:Parameter) REQUIRE n.code IS UNIQUE;',
        'CREATE CONSTRAINT rule_code IF NOT EXISTS FOR (n:Rule) REQUIRE n.code IS UNIQUE;',
        'CREATE CONSTRAINT safe_code IF NOT EXISTS FOR (n:SafetyBoundary) REQUIRE n.code IS UNIQUE;',
        'CREATE CONSTRAINT stage_code IF NOT EXISTS FOR (n:ConstructionStage) REQUIRE n.code IS UNIQUE;',
        '',
        '// Example LOAD CSV (adjust file URL):',
        "// LOAD CSV WITH HEADERS FROM 'file:///Scene.csv' AS row",
        "// MERGE (n:Scene {code: row['code:ID']})",
        '// SET n.name_zh = row.name_zh, n.description = row.description, n.knowledge_status = row.knowledge_status;',
        '',
        '// Sample queries after import:',
        "// MATCH (s:SubScene {code:'TBM-ANN'})-[r:CANDIDATE_MECHANISM]->(m:GroutingMechanism)",
        '// RETURN s.code, m.code, r.grade, r.condition_expression, r.knowledge_status ORDER BY m.code;',
        '// MATCH (r:Rule)-[:ENFORCES]->(b:SafetyBoundary) RETURN r.code, b.code;',
    ]
    (ROOT/'06_neo4j'/'import.cypher').write_text(chr(10).join(lines)+chr(10), encoding='utf-8')
    readme = [
        '# Neo4j 导入说明（D05 V0.1）',
        '',
        '## 环境事实',
        '- D05 生成环境未安装 Neo4j / Docker，**未执行实际导入与图查询**。',
        '- 本目录提供节点/关系 CSV 与 import.cypher 模板，供本地 Neo4j 验证。',
        '',
        '## 建议步骤',
        '1. 安装 Neo4j Desktop 或社区版，创建空库。',
        '2. 将 nodes/ 与 relationships/ 下 CSV 放入 Neo4j import 目录。',
        '3. 按 import.cypher 建唯一约束后 LOAD CSV。',
        '4. 运行文件末尾样例查询，核对 50 子类 x 6 机理适用性边与 12 条安全边界映射。',
        '',
        '## 不得宣称',
        '在未真正导入并查询前，不得写「已导入 Neo4j 成功」。',
        '',
    ]
    (ROOT/'06_neo4j'/'README_IMPORT.md').write_text(chr(10).join(readme), encoding='utf-8')

def validate():
    errors=[]; warnings=[]; stats={}
    scene_codes={c for c,_,_ in SCENES}
    sub_codes={c for c,_,_,_ in SUBSCENES}
    mech_codes={c for c,_,_ in MECHANISMS}
    param_codes={c for c,*_ in PARAMETERS}
    rule_ids={r[0] for r in RULES}|{s[0] for s in SAFETY}
    if len(SCENES)!=9: errors.append('场景数应为9，实际%d'%len(SCENES))
    if len(SUBSCENES)!=50: errors.append('子类数应为50，实际%d'%len(SUBSCENES))
    if len(MECHANISMS)!=6: errors.append('机理数应为6，实际%d'%len(MECHANISMS))
    if len(SAFETY)!=12: errors.append('安全边界应为12，实际%d'%len(SAFETY))
    if set(MATRIX.keys())!=sub_codes:
        errors.append('矩阵键与子类不一致: missing=%s extra=%s'%(sorted(sub_codes-set(MATRIX)), sorted(set(MATRIX)-sub_codes)))
    for code,parent,name,obj in SUBSCENES:
        if parent not in scene_codes: errors.append('子类 %s 父场景 %s 不存在'%(code,parent))
        if code.startswith('PUL') and parent!='SC-PUL': errors.append('%s 应隶属 SC-PUL'%code)
    app_path=ROOT/'03_rules'/'Applicability_Edges.jsonl'
    edges=[json.loads(line) for line in app_path.read_text(encoding='utf-8').splitlines() if line.strip()]
    stats['applicability_edges']=len(edges)
    if len(edges)!=300: errors.append('适用性边应为300，实际%d'%len(edges))
    required_fields=['grade','condition_expression','scope','evidence_refs','knowledge_status','uncertainty','reviewed_by','valid_from','supersedes']
    u_rows=[]
    for e in edges:
        if e['from'] not in sub_codes: errors.append('适用性边起点无效: '+e['relation_id'])
        if e['to'] not in mech_codes: errors.append('适用性边终点无效: '+e['relation_id'])
        if e['grade'] not in ALLOWED_GRADES: errors.append('非法 grade: %s=%s'%(e['relation_id'], e['grade']))
        for field in required_fields:
            if field not in e: errors.append('适用性边缺字段 %s: %s'%(field, e['relation_id']))
        if e['knowledge_status']=='approved': errors.append('禁止 approved: '+e['relation_id'])
        if e['knowledge_status'] not in ALLOWED_STATUS: errors.append('非法 knowledge_status: '+e['relation_id'])
    for sub,tup in MATRIX.items():
        if tup[7]:
            grades=tup[:6]
            if any(grade_base(g)!='U' for g in grades):
                errors.append('补行 %s 应全 U，实际 %s'%(sub, grades))
            u_rows.append(sub)
    stats['u_supplement_rows']=len(u_rows)
    if len(u_rows)!=18: errors.append('补行 U 应为18，实际%d: %s'%(len(u_rows), u_rows))
    for c,n,f in MECHANISMS:
        if any(x in n for x in ['水泥','袖阀','化学浆']):
            errors.append('机理名疑似材料/工艺混层: '+c)
    with (ROOT/'02_vocabulary'/'Parameter.csv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f):
            if ('待项目' not in row['value_slot']) and row['value_slot']!='不适用(路径规则)':
                errors.append('参数数值槽疑似编造: %s=%s'%(row['code'], row['value_slot']))
            if row['code'] not in param_codes: errors.append('未知参数: '+row['code'])
    with (ROOT/'03_rules'/'Parameter_Rules.csv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f):
            if row['knowledge_status']=='approved': errors.append('规则不得 approved: '+row['rule_id'])
            if row['parameter_id'] and row['parameter_id'] not in param_codes:
                errors.append('规则参数引用无效: %s -> %s'%(row['rule_id'], row['parameter_id']))
            if re.search(r'\d+\.\d+', row.get('value_slot') or ''):
                errors.append('规则 value_slot 疑似含数值: '+row['rule_id'])
    for rel_file, start_set, end_set in [
        ('HAS_SUBSCENE.csv', scene_codes, sub_codes),
        ('CANDIDATE_MECHANISM.csv', sub_codes, mech_codes),
        ('ENFORCES.csv', rule_ids, {s[0] for s in SAFETY}),
        ('REQUIRES_PARAMETER.csv', rule_ids, param_codes),
    ]:
        path=ROOT/'06_neo4j'/'relationships'/rel_file
        with path.open(encoding='utf-8') as f:
            rows=list(csv.DictReader(f))
        stats[rel_file]=len(rows)
        for row in rows:
            if row[':START_ID'] not in start_set: errors.append('%s 起点无效: %s %s'%(rel_file, row['relation_id'], row[':START_ID']))
            if row[':END_ID'] not in end_set: errors.append('%s 终点无效: %s %s'%(rel_file, row['relation_id'], row[':END_ID']))
            if row['knowledge_status']=='approved': errors.append('%s 禁止 approved: %s'%(rel_file, row['relation_id']))
    with (ROOT/'04_evidence'/'Evidence.csv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f):
            if row['page_or_clause'].strip(): errors.append('证据不得填写未核验条款号: '+row['evidence_id'])
            if row['review_status']=='approved': errors.append('证据不得 approved: '+row['evidence_id'])
    expected_scenes={'SC-EXC','SC-TBM','SC-HDD','SC-PUL','SC-SNK','SC-SUP','SC-PILE','SC-LIN','SC-BUR'}
    if scene_codes!=expected_scenes: errors.append('九场景码被改动: '+str(scene_codes))
    expected_mechs={'GM-PER','GM-FRA','GM-COM','GM-JET','GM-FIL','GM-MIX'}
    if mech_codes!=expected_mechs: errors.append('六机理码被改动: '+str(mech_codes))
    neo4j_nodes=len(SCENES)+len(SUBSCENES)+len(MECHANISMS)+len(PARAMETERS)+len(STAGES)+len(SAFETY)+len(RULES)+len(SAFETY)+1
    stats.update({
        'neo4j_node_rows': neo4j_nodes,
        'scene_nodes': len(SCENES),
        'subscene_nodes': len(SUBSCENES),
        'mechanism_nodes': len(MECHANISMS),
        'parameter_nodes': len(PARAMETERS),
        'stage_nodes': len(STAGES),
        'safety_nodes': len(SAFETY),
        'rule_nodes': len(RULES)+len(SAFETY),
        'evidence_nodes': 1,
    })
    report={
        'package_version': PKG_VERSION,
        'validated_at': TODAY,
        'neo4j_import_executed': False,
        'neo4j_query_executed': False,
        'validation_mode': 'offline_structure_reference_constraint',
        'stats': stats,
        'u_supplement_codes': u_rows,
        'error_count': len(errors),
        'warning_count': len(warnings),
        'errors': errors,
        'warnings': warnings,
        'passed': len(errors)==0,
    }
    write_json(ROOT/'07_validation'/'validation_report.json', report)
    return report

def build_manifest(rel_counts, report):
    n_has,n_cand,n_enf,n_req=rel_counts
    write_json(ROOT/'manifest.json', {
        'name':'DWG-KG D05 Graph Data Package',
        'version': PKG_VERSION,
        'status':'draft',
        'created': TODAY,
        'source_commit_main':'eb17c4b919f754cb6e03b004f264258341a20690',
        'source_docs':[
            'DWG-KG_D01_项目章程与本体标准_V0.1.md',
            'DWG-KG_D02_八大施工场景分解与场景知识卡_V0.2.md',
            'DWG-KG_D03_注浆工艺适用性矩阵_V0.3.md',
            'DWG-KG_D04_工程参数与风险规则库_V0.3.md',
            'DWG-KG_项目上下文交接文件_V0.6.md',
        ],
        'storage_preference':'LPG/Neo4j',
        'import_executed': False,
        'counts':{
            'scenes':9,'subscenes':50,'mechanisms':6,
            'parameters': len(PARAMETERS),
            'safety_boundaries':12,
            'parameter_rules': len(RULES),
            'applicability_edges': n_cand,
            'has_subscene_edges': n_has,
            'enforces_edges': n_enf,
            'requires_parameter_edges': n_req,
        },
        'validation_passed': report['passed'],
        'notes':[
            '18 D03 补行保持全 U，未新定级',
            '无 approved 状态',
            '未编造规范条款号与通用注浆数值',
            '本环境未安装 Neo4j，未做真实导入/查询',
        ],
    })
    (ROOT/'CHANGELOG.md').write_text(
        '# D05 Package CHANGELOG\n\n## V0.1.0 — %s\n- 首包：九场景、50 子类、六机理、D03 适用性边、D04 规则与十二条安全边界。\n- JSON Schema 与离线校验。\n- Neo4j CSV + import.cypher 模板；**未执行真实导入**。\n- 状态：draft；无 approved。\n'%TODAY,
        encoding='utf-8')

def main():
    build_nodes()
    rel_counts=build_relationships()
    build_neo4j_nodes()
    build_schemas()
    build_import_cypher()
    report=validate()
    build_manifest(rel_counts, report)
    # copy standalone validator
    val_path=ROOT/'07_validation'/'validate_package.py'
    val_path.write_text(
        "#!/usr/bin/env python3\n# Re-run offline validation against generated package.\n"+
        "import json,sys\nfrom pathlib import Path\n"+
        "sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'work'))\n"+
        "from generate_d05_package import validate\n"+
        "r=validate()\nprint(json.dumps(r, ensure_ascii=False, indent=2))\n"+
        "raise SystemExit(0 if r['passed'] else 1)\n",
        encoding='utf-8')
    print(json.dumps({'passed':report['passed'],'errors':report['error_count'],'warnings':report['warning_count'],'stats':report['stats']}, ensure_ascii=False, indent=2))
    if not report['passed']:
        for e in report['errors']:
            print('ERROR:', e)
        raise SystemExit(1)

if __name__=='__main__':
    main()
