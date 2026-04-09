def generate_summary(risk_results):

    high = sum(1 for r in risk_results if r == "HIGH RISK")
    low = sum(1 for r in risk_results if r == "LOW RISK")

    summary = f"""
Contract Risk Summary
---------------------
High Risk Clauses : {high}
Low Risk Clauses  : {low}
"""

    return summary