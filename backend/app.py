from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request


ROOT = Path(__file__).resolve().parent.parent
app = Flask(__name__, static_folder=ROOT / "frontend", static_url_path="")
model_bundle = joblib.load(ROOT / "modelo_treinado" / "modelo_treinado_gnb.joblib")
model = model_bundle["modelo"]
feature_order = model_bundle["features"]
#threshold = model_bundle["limiar"]

class_indices = {label: index for index, label in enumerate(model.classes_)}
use_age_rule = all(
    k in model_bundle for k in ("limiar_jovem", "limiar_padrao", "idade_corte")
)
if use_age_rule:
  young_threshold = float(model_bundle["limiar_jovem"])
  default_threshold = float(model_bundle["limiar_padrao"])
  age_cutoff = model_bundle["idade_corte"]
else:
  fixed_threshold = float(model_bundle["limiar"])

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

    # Mantém a ordem das variáveis usada no treinamento.
    features = pd.DataFrame([values], columns=feature_order)
    probabilities = model.predict_proba(features)[0]
    pos_prob = float(probabilities[class_indices[1]])

    if use_age_rule:
        if values["Idade"] <= age_cutoff:
            applied_threshold = young_threshold
        else:
             applied_threshold = default_threshold
    else:
        applied_threshold = fixed_threshold

    # Aplica o limiar da classe positiva e retorna a probabilidade da classe prevista.
    prediction = int(probabilities[class_indices[1]] >= applied_threshold)
    probability = float(probabilities[class_indices[prediction]])
    return jsonify(
    prediction=prediction,
    label=LABELS[prediction],
    probability=probability,
    appliedThreshold=applied_threshold,
)
