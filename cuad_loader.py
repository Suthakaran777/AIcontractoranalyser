def load_cuad(path):
    import json

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    clauses = []
    labels = []

    for item in data["data"]:
        for para in item["paragraphs"]:
            context = para["context"]

            for qa in para["qas"]:
                question = qa["question"].lower()

                clauses.append(context)

                # 🔥 MAP TO RISK
                if any(word in question for word in [
                    "termination", "liability", "penalty", "breach", "indemnity"
                ]):
                    labels.append("HIGH RISK")
                else:
                    labels.append("LOW RISK")

    return clauses, labels