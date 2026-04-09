def detect_ambiguity(clause):

    ambiguous_words = [
        "may",
        "might",
        "could",
        "reasonable",
        "approximate",
        "generally"
    ]

    for word in ambiguous_words:
        if word in clause.lower():
            return True

    return False