# Modelo treinado com Teorema de Naive Bayes
Repositório para desenvolvimento do trabalho da disciplina de probabilidade.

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

Abra [http://127.0.0.1:5000](http://127.0.0.1:5000), preencha o formulário e clique em **Prever**. O Flask serve a página e usa o classificador Naive Bayes salvo em `modelo_treinado/modelo_treinado_gnb.joblib`.

- `backend/app.py` serve o formulário e recebe os nove campos numéricos em `POST /predict`. Retorna `prediction`, `label` e `probability` (probabilidade estimada da classe prevista, entre 0 e 1) em JSON. Entradas inválidas retornam HTTP 400 e um campo `error`.
- `frontend/` contém a página, os estilos e o código que envia o formulário e exibe a classe prevista.
- `modelo_treinado/` contém o notebook, o modelo salvo e as versões das bibliotecas de treinamento.

A classe `0` significa “Sem indicativo de diabetes” e a classe `1` significa “Indicativo de pré-diabetes ou diabetes”. O IMC aceito vai de 12 a 98, intervalo observado nos dados. O notebook compara GaussianNB e variações de CategoricalNB; o modelo selecionado usa as nove variáveis do formulário, discretiza o IMC em faixas e aplica o limiar escolhido na validação, salvo junto ao modelo. A seleção prioriza F1 da classe positiva, então a acurácia pode ficar abaixo da referência que sempre prevê a classe majoritária. [Base de dados CDC Diabetes Health Indicators](https://archive.ics.uci.edu/dataset/891/cdc%2Bdiabetes%2Bhealth%2Bindicators)

## Testes

```powershell
.\.venv\Scripts\python.exe -m unittest -v
```

Sem ambiente virtual, execute `py -3.14 -m unittest -v`.
