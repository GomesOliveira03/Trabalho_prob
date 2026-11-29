from math import exp
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request


ROOT = Path(__file__).resolve().parent.parent
app = Flask(__name__, static_folder=ROOT / "frontend", static_url_path="")
models = joblib.load(ROOT / "modelo_treinado" / "modelo_treinado.joblib")

# Campo do JSON, coluna usada no treinamento e intervalo aceito.
FIELDS = {
    "physicalActivity": ("Atividade_Fisica", 0, 1),
    "highChol": ("Colesterol_Alto", 0, 1),
    "difficultyWalking": ("Dificuldade_Caminhar", 0, 1),
    "heartDisease": ("Doenca_Cardiaca_ou_Ataque", 0, 1),
    "highBP": ("Pressao_Alta", 0, 1),
    "sex": ("Sexo", 0, 1),
    "ageGroup": ("Idade", 1, 13),
    "generalHealth": ("Saude_Geral", 1, 5),
    "bmi": ("IMC", 12, 98),
}

LABELS = ("Sem indicativo de diabetes", "Indicativo de pré-diabetes ou diabetes")


@app.get("/")
def index():
    return app.send_static_file("index.html")


@app.post("/predict")
def predict():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify(error="Envie os dados do formulário em JSON."), 400

    values = {}
    for field, (column, minimum, maximum) in FIELDS.items():
        value = payload.get(field)
        allowed_types = (int, float) if field == "bmi" else (int,)
        if type(value) not in allowed_types or not minimum <= value <= maximum:
            return jsonify(error=f"Valor inválido para {field}. Use um valor de {minimum} a {maximum}."), 400
        values[column] = value

    features = pd.DataFrame([values])
    # Combina os três modelos Naive Bayes conforme o notebook.
    log_scores = sum(
        model.predict_log_proba(features[model.feature_names_in_])[0]
        for model in models.values()
    ) - 2 * models["bnb"].class_log_prior_

    # Comparar as pontuações logarítmicas equivale a aplicar o limiar de 50% do notebook.
    prediction = int(log_scores[1] >= log_scores[0])
    # Normaliza as pontuações logarítmicas combinadas e evita estouro numérico.
    probability = 1 / (1 + exp(float(log_scores[1 - prediction] - log_scores[prediction])))
    return jsonify(prediction=prediction, label=LABELS[prediction], probability=probability)
