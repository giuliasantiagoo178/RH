import re
import unicodedata

def normalize_text(s):
    s = (s or "")
    s = unicodedata.normalize("NFKD", s)
    s = s.encode("ascii", "ignore").decode("ascii")  # remove acentos
    s = s.lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def score_text(text, requisitos):
    text_norm = normalize_text(text)
    found, missing = [], []
    for r in requisitos:
        r_norm = normalize_text(r)
        if r_norm in text_norm:
            found.append(r)
        else:
            missing.append(r)
    score = int((len(found) / len(requisitos)) * 100) if requisitos else 0
    return score, missing

def match_resumes(candidatos, requisitos, extract_func=None):
    """
    Gera ranking considerando múltiplas fontes de texto do candidato:
    - texto_cv (quando já existe no banco)
    - texto extraído do PDF (quando arquivo_cv existe e extract_func foi fornecida)
    - habilidades (campo textual cadastrado no banco)
    - experiencia (campo textual cadastrado no banco)
    """
    results = []
    for c in candidatos:
        partes_texto = []

        # Texto já salvo no banco
        if c.get('texto_cv'):
            partes_texto.append(c['texto_cv'])

        # Texto extraído de PDF, se houver arquivo e função
        if extract_func and c.get('arquivo_cv'):
            try:
                extraido = extract_func(c['arquivo_cv'])
                if extraido:
                    partes_texto.append(extraido)
            except Exception:
                # Em produção, logaria o erro; aqui seguimos com o que temos
                pass

        # Campos adicionais do banco ajudam o matching
        if c.get('habilidades'):
            partes_texto.append(c['habilidades'])
        if c.get('experiencia'):
            partes_texto.append(c['experiencia'])

        texto = " ".join(p for p in partes_texto if p)

        score, missing = score_text(texto, requisitos)
        results.append({
            "nome": c.get('nome', ''),
            "email": c.get('email', ''),
            "score": score,
            "faltam": missing,
        })

    results.sort(key=lambda x: x['score'], reverse=True)
    return results
