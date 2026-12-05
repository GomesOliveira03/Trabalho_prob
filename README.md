# Classificador de Diabetes com Teorema de Naive Bayes

Repositório dedicado ao trabalho da disciplina de Probabilidade. O objetivo deste projeto é desenvolver e treinar um modelo de *Machine Learning* baseado no classificador **Naive Bayes**.

## Objetivo do Modelo
Treinado com dados clínicos e comportamentais de indivíduos com e sem histórico da condição, o modelo tem como finalidade estimar, a partir das respostas preenchidas no formulário, a probabilidade de uma pessoa apresentar **diabetes**, **pré-diabetes** ou **ausência da condição**.

## ⚠️ Atenção
Este sistema possui finalidade **exclusivamente acadêmica e educacional**, não devendo ser utilizado como ferramenta de triagem ou diagnóstico médico oficial. Para avaliação clínica e diagnóstico preciso, procure um profissional da área da saúde.



## Executar a aplicação

Na raiz do repositório, em um terminal PowerShell, use Python 3.14, versão testada com as dependências atuais. O ambiente virtual é recomendado para isolar as dependências, mas é opcional. Escolha uma das formas abaixo.

**Com ambiente virtual (recomendado):**

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\.venv\Scripts\python.exe -m flask --app backend.app run
```

**Sem ambiente virtual:**

```powershell
py -3.14 -m pip install -r backend/requirements.txt
py -3.14 -m flask --app backend.app run
```

Use o mesmo Python nos dois comandos. Sem ambiente virtual, as dependências são instaladas globalmente e podem afetar outros projetos.

Abra [http://127.0.0.1:5000](http://127.0.0.1:5000), preencha o formulário e clique em **Prever**. O Flask serve a página e usa o Naive Bayes salvo em `modelo_treinado/modelo_treinado.joblib`.

- `backend/app.py` serve o formulário e recebe os nove campos numéricos em `POST /predict`. Retorna `prediction`, `label` e `probability` (probabilidade estimada da classe prevista, entre 0 e 1) em JSON. Entradas inválidas retornam HTTP 400 e um campo `error`.
- `frontend/` contém a página, os estilos e o código que envia o formulário e exibe a classe prevista.
- `modelo_treinado/` contém o notebook, o modelo salvo e as versões das bibliotecas de treinamento.

A classe `0` significa sem indicativo e a classe `1` significa indicativo de pré-diabetes ou diabetes. O modelo atual é um CategoricalNB com IMC em 10 faixas, alpha 0.1 e limiar 0.3043, escolhido pelo F1 positivo na validação. No teste desta divisão: acurácia 79.61%, precisão 36.08%, recall 60.03%, F1 0.4508 e ROC-AUC 0.8149. A acurácia é inferior à referência de 86.07% ao prever sempre a classe majoritária; a escolha prioriza recuperar positivos e traz falsos positivos. O resultado é experimental, não diagnostica e não estima risco individual calibrado. [Base de dados CDC Diabetes Health Indicators](https://archive.ics.uci.edu/dataset/891/cdc%2Bdiabetes%2Bhealth%2Bindicators)
