from pdfminer.high_level import extract_text
import os

def extract_text_from_pdf(path):
    """Extrai texto de um PDF, se existir"""
    if not os.path.exists(path):
        return ""
    try:
        text = extract_text(path)
        return text.strip()
    except Exception as e:
        print(f"Erro ao extrair texto de {path}: {e}")
        return ""
