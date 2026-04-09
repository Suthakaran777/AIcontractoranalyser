import nltk

def split_clauses(text):
    clauses = nltk.sent_tokenize(text)
    return clauses