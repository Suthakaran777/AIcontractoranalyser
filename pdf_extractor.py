from pdfminer.high_level import extract_text

def extract_contract_text(file_path):
    text = extract_text(file_path)
    return text