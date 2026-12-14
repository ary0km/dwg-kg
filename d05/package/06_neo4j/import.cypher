// DWG-KG D05 V0.1 Neo4j import helper (manual / local)
// NOT executed in D05 generation environment (no Neo4j present).
// Do not claim import success unless queries actually run.

CREATE CONSTRAINT scene_code IF NOT EXISTS FOR (n:Scene) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT subscene_code IF NOT EXISTS FOR (n:SubScene) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT mech_code IF NOT EXISTS FOR (n:GroutingMechanism) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT param_code IF NOT EXISTS FOR (n:Parameter) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT rule_code IF NOT EXISTS FOR (n:Rule) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT safe_code IF NOT EXISTS FOR (n:SafetyBoundary) REQUIRE n.code IS UNIQUE;
CREATE CONSTRAINT stage_code IF NOT EXISTS FOR (n:ConstructionStage) REQUIRE n.code IS UNIQUE;

// Example LOAD CSV (adjust file URL):
// LOAD CSV WITH HEADERS FROM 'file:///Scene.csv' AS row
// MERGE (n:Scene {code: row['code:ID']})
// SET n.name_zh = row.name_zh, n.description = row.description, n.knowledge_status = row.knowledge_status;

// Sample queries after import:
// MATCH (s:SubScene {code:'TBM-ANN'})-[r:CANDIDATE_MECHANISM]->(m:GroutingMechanism)
// RETURN s.code, m.code, r.grade, r.condition_expression, r.knowledge_status ORDER BY m.code;
// MATCH (r:Rule)-[:ENFORCES]->(b:SafetyBoundary) RETURN r.code, b.code;
