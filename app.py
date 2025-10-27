from flask import Flask, request, jsonify, render_template
import mysql.connector
from dotenv import load_dotenv
import os
import json
from resume_matcher import match_resumes
from utils_pdf import extract_text_from_pdf

load_dotenv()

app = Flask(__name__)

def get_db_conn():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        database=os.getenv("DB_NAME")
    )

@app.route("/match", methods=["POST"])
def match_candidates():
    data = request.get_json()
    vaga = data.get("vaga", "")
    requisitos = data.get("requisitos", [])
    usuario = data.get("usuario", "gerente")

    conn = get_db_conn()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM candidatos")
    candidatos = cursor.fetchall()

    for c in candidatos:
        if c.get('arquivo_cv') and not os.path.isabs(c['arquivo_cv']):
            c['arquivo_cv'] = os.path.join(os.getcwd(), c['arquivo_cv'])

    ranking = match_resumes(candidatos, requisitos, extract_func=extract_text_from_pdf)
    top3 = ranking[:3]

    cursor.execute(
        "INSERT INTO historico_buscas (vaga, requisitos, resultados, usuario) VALUES (%s, %s, %s, %s)",
        (vaga, json.dumps(requisitos), json.dumps(top3), usuario)
    )
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify(top3)


@app.route("/")
def contratar_page():
    # Renderiza o formulário e deixa o JS chamar /match
    return render_template("contratar.html")


if __name__ == "__main__":
    app.run(debug=True)
