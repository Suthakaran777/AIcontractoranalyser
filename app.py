import streamlit as st
from src.pdf_extractor import extract_contract_text
from src.clause_splitter import split_clauses
from src.risk_classifier import classify_risk
from src.ambiguity_detector import detect_ambiguity
from src.summary_generator import generate_summary
from src.ner_module import extract_entities

st.title("📄 AI Contract Risk Analyzer")

uploaded_file = st.file_uploader("Upload Contract PDF", type=["pdf"])

if uploaded_file is not None:

    # Save file temporarily
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    st.success("File uploaded successfully!")

    # Extract text
    text = extract_contract_text("temp.pdf")

    # Split clauses
    clauses = split_clauses(text)

    st.subheader("📊 Analysis Results")
    st.write(f"Total Clauses: {len(clauses)}")

    # Risk analysis
    risk_results = []
    high_risk = []
    ambiguous = []

    for clause in clauses:
        risk = classify_risk(clause)
        risk_results.append(risk)

        if risk == "HIGH RISK":
            high_risk.append(clause)

        if detect_ambiguity(clause):
            ambiguous.append(clause)

    # Show High Risk Clauses
    st.subheader("⚠️ High Risk Clauses")
    for c in high_risk[:5]:
        st.write(c[:300] + "...")

    # Show Ambiguous Clauses
    st.subheader("❗ Ambiguous Clauses")
    for c in ambiguous[:5]:
        st.write(c[:300] + "...")

    # Entities
    st.subheader("🏷️ Named Entities")
    entities = extract_entities(text)
    st.write(entities[:10])

    # Summary
    st.subheader("📌 Risk Summary")
    st.text(generate_summary(risk_results))

    # Score
    total = len(risk_results)
    high = risk_results.count("HIGH RISK")

    if total > 0:
        score = (high / total) * 100
    else:
        score = 0

    st.subheader("📈 Overall Risk Score")
    st.write(f"{score:.2f}%")