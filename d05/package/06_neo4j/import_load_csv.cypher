// DWG-KG D05 V0.1 executable LOAD CSV import
// Generated for local Neo4j Community verification.
// Does not replace import.cypher template; run via cypher-shell against a fresh DB.
// Auth: local only. Do not treat as production credentials.

CREATE CONSTRAINT scene_code IF NOT EXISTS FOR (n:Scene) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT subscene_code IF NOT EXISTS FOR (n:SubScene) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT mech_code IF NOT EXISTS FOR (n:GroutingMechanism) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT param_code IF NOT EXISTS FOR (n:Parameter) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT rule_code IF NOT EXISTS FOR (n:Rule) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT safe_code IF NOT EXISTS FOR (n:SafetyBoundary) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT stage_code IF NOT EXISTS FOR (n:ConstructionStage) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT evidence_code IF NOT EXISTS FOR (n:Evidence) REQUIRE n.code IS UNIQUE;

LOAD CSV WITH HEADERS FROM 'file:///Scene.csv' AS row
MERGE (n:Scene {code: row['code:ID']})
SET n.name_zh = row.name_zh,
    n.description = row.description,
    n.knowledge_status = row.knowledge_status;

LOAD CSV WITH HEADERS FROM 'file:///SubScene.csv' AS row
MERGE (n:SubScene {code: row['code:ID']})
SET n.parent_scene = row.parent_scene,
    n.name_zh = row.name_zh,
    n.main_object = row.main_object,
    n.knowledge_status = row.knowledge_status;

LOAD CSV WITH HEADERS FROM 'file:///GroutingMechanism.csv' AS row
MERGE (n:GroutingMechanism {code: row['code:ID']})
SET n.name_zh = row.name_zh,
    n.feature = row.feature,
    n.knowledge_status = row.knowledge_status;

LOAD CSV WITH HEADERS FROM 'file:///Parameter.csv' AS row
MERGE (n:Parameter {code: row['code:ID']})
SET n.name_zh = row.name_zh,
    n.symbol = row.symbol,
    n.unit = row.unit,
    n.notes = row.notes,
    n.knowledge_status = row.knowledge_status,
    n.value_slot = row.value_slot;

LOAD CSV WITH HEADERS FROM 'file:///ConstructionStage.csv' AS row
MERGE (n:ConstructionStage {code: row['code:ID']})
SET n.name_zh = row.name_zh,
    n.knowledge_status = row.knowledge_status;

LOAD CSV WITH HEADERS FROM 'file:///SafetyBoundary.csv' AS row
MERGE (n:SafetyBoundary {code: row['code:ID']})
SET n.title = row.title,
    n.statement = row.statement,
    n.knowledge_status = row.knowledge_status;

LOAD CSV WITH HEADERS FROM 'file:///Rule.csv' AS row
MERGE (n:Rule {code: row['code:ID']})
SET n.title = row.title,
    n.category = row.category,
    n.parameter_id = row.parameter_id,
    n.unit = row.unit,
    n.measure_point = row.measure_point,
    n.knowledge_status = row.knowledge_status;

LOAD CSV WITH HEADERS FROM 'file:///Evidence.csv' AS row
MERGE (n:Evidence {code: row['code:ID']})
SET n.evidence_type = row.evidence_type,
    n.title = row.title,
    n.review_status = row.review_status,
    n.evidence_level = row.evidence_level;

LOAD CSV WITH HEADERS FROM 'file:///HAS_SUBSCENE.csv' AS row
MATCH (a:Scene {code: row[':START_ID']})
MATCH (b:SubScene {code: row[':END_ID']})
MERGE (a)-[r:HAS_SUBSCENE {relation_id: row.relation_id}]->(b)
SET r.condition_expression = row.condition_expression,
    r.scope = row.scope,
    r.evidence_refs = row.evidence_refs,
    r.knowledge_status = row.knowledge_status,
    r.uncertainty = row.uncertainty,
    r.reviewed_by = row.reviewed_by,
    r.valid_from = row.valid_from,
    r.valid_to = row.valid_to,
    r.supersedes = row.supersedes,
    r.version = row.version;

LOAD CSV WITH HEADERS FROM 'file:///CANDIDATE_MECHANISM.csv' AS row
MATCH (a:SubScene {code: row[':START_ID']})
MATCH (b:GroutingMechanism {code: row[':END_ID']})
MERGE (a)-[r:CANDIDATE_MECHANISM {relation_id: row.relation_id}]->(b)
SET r.grade = row.grade,
    r.condition_expression = row.condition_expression,
    r.scope = row.scope,
    r.evidence_refs = row.evidence_refs,
    r.knowledge_status = row.knowledge_status,
    r.uncertainty = row.uncertainty,
    r.reviewed_by = row.reviewed_by,
    r.valid_from = row.valid_from,
    r.valid_to = row.valid_to,
    r.supersedes = row.supersedes,
    r.version = row.version,
    r.evidence_class = row.evidence_class;

LOAD CSV WITH HEADERS FROM 'file:///ENFORCES.csv' AS row
MATCH (a:Rule {code: row[':START_ID']})
MATCH (b:SafetyBoundary {code: row[':END_ID']})
MERGE (a)-[r:ENFORCES {relation_id: row.relation_id}]->(b)
SET r.condition_expression = row.condition_expression,
    r.scope = row.scope,
    r.evidence_refs = row.evidence_refs,
    r.knowledge_status = row.knowledge_status,
    r.uncertainty = row.uncertainty,
    r.reviewed_by = row.reviewed_by,
    r.valid_from = row.valid_from,
    r.valid_to = row.valid_to,
    r.supersedes = row.supersedes,
    r.version = row.version;

LOAD CSV WITH HEADERS FROM 'file:///REQUIRES_PARAMETER.csv' AS row
MATCH (a:Rule {code: row[':START_ID']})
MATCH (b:Parameter {code: row[':END_ID']})
MERGE (a)-[r:REQUIRES_PARAMETER {relation_id: row.relation_id}]->(b)
SET r.condition_expression = row.condition_expression,
    r.scope = row.scope,
    r.evidence_refs = row.evidence_refs,
    r.knowledge_status = row.knowledge_status,
    r.uncertainty = row.uncertainty,
    r.reviewed_by = row.reviewed_by,
    r.valid_from = row.valid_from,
    r.valid_to = row.valid_to,
    r.supersedes = row.supersedes,
    r.version = row.version;
