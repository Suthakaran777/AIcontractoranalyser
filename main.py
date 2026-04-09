from src.pdf_extractor import extract_contract_text
from src.clause_splitter import split_clauses
from src.risk_classifier import classify_risk
from src.ambiguity_detector import detect_ambiguity
from src.summary_generator import generate_summary
from src.dependency_parser import parse_dependencies
from src.ner_module import extract_entities

file = "dataset/sampledata.pdf"

# STEP 1: Extract text
text = extract_contract_text(file)

# STEP 2: Split clauses
clauses = split_clauses(text)

print("\n===== CONTRACT ANALYSIS REPORT =====\n")
print(f"Total Clauses: {len(clauses)}\n")

# STEP 3: Dependency Tree (1 clause demo)
print("\n===== DEPENDENCY TREE =====\n")
parse_dependencies(clauses[0])

# STEP 4: NER
print("\n===== ENTITIES =====\n")
entities = extract_entities(text)
print(entities[:10])

# STEP 5: Risk Analysis
risk_results = []
high_risk_clauses = []
ambiguous_clauses = []

for clause in clauses:

    risk = classify_risk(clause)
    risk_results.append(risk)

    if risk == "HIGH RISK":
        high_risk_clauses.append(clause)

    if detect_ambiguity(clause):
        ambiguous_clauses.append(clause)

# STEP 6: Show Top High Risk Clauses
print("\n===== TOP 5 HIGH RISK CLAUSES =====\n")
for clause in high_risk_clauses[:5]:
    print("-", clause[:150], "...\n")

# STEP 7: Show Ambiguous Clauses
print("\n===== AMBIGUOUS CLAUSES =====\n")
for clause in ambiguous_clauses[:5]:
    print("-", clause[:150], "...\n")

# STEP 8: Risk Score
total = len(risk_results)
high = risk_results.count("HIGH RISK")

if total > 0:
    score = (high / total) * 100
else:
    score = 0

print(f"\nOverall Risk Score: {score:.2f}%")

# STEP 9: Summary
summary = generate_summary(risk_results)
print(summary)