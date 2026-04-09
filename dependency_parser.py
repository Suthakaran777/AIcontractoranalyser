import spacy

nlp = spacy.load("en_core_web_sm")

def parse_dependencies(clause):
    doc = nlp(clause)

    for token in doc:
        print(token.text, "->", token.dep_, "->", token.head.text)