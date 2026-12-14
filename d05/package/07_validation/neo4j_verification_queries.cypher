
// Q1 counts by label
MATCH (n) RETURN labels(n)[0] AS label, count(*) AS cnt ORDER BY label;

// Q2 total nodes
MATCH (n) RETURN count(n) AS total_nodes;

// Q3 relationship counts
MATCH ()-[r]->() RETURN type(r) AS rel_type, count(*) AS cnt ORDER BY rel_type;

// Q4 total relationships
MATCH ()-[r]->() RETURN count(r) AS total_rels;

// Q5 TBM-ANN applicability
MATCH (s:SubScene {code:'TBM-ANN'})-[r:CANDIDATE_MECHANISM]->(m:GroutingMechanism)
RETURN s.code AS subscene, m.code AS mechanism, r.grade AS grade, r.condition_expression AS condition_expression, r.knowledge_status AS knowledge_status
ORDER BY m.code;

// Q6 all-U supplement subclasses (all six grades U)
MATCH (s:SubScene)-[r:CANDIDATE_MECHANISM]->(:GroutingMechanism)
WITH s.code AS code, collect(DISTINCT r.grade) AS grades
WHERE size(grades)=1 AND grades[0]='U'
RETURN code ORDER BY code;

// Q7 approved count on applicability edges
MATCH ()-[r:CANDIDATE_MECHANISM]->()
WHERE r.knowledge_status = 'approved'
RETURN count(r) AS approved_applicability_edges;

// Q8 any approved on any relationship
MATCH ()-[r]->()
WHERE r.knowledge_status = 'approved'
RETURN count(r) AS approved_relationships;

// Q9 any approved nodes
MATCH (n)
WHERE n.knowledge_status = 'approved' OR n.review_status = 'approved'
RETURN count(n) AS approved_nodes;

// Q10 SNK-WALL conditions
MATCH (s:SubScene {code:'SNK-WALL'})-[r:CANDIDATE_MECHANISM]->(m:GroutingMechanism)
RETURN s.code AS subscene, m.code AS mechanism, r.grade AS grade, r.condition_expression AS condition_expression, r.uncertainty AS uncertainty
ORDER BY m.code;

RETURN 'neo4j_version_probe' AS marker;
CALL dbms.components() YIELD name, versions, edition RETURN name, versions, edition;
