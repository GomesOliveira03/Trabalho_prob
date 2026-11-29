# Modelo treinado com Teorema de Naive Bayes
Repositório para desenvolvimento do trabalho da disciplina de probabilidade.

## Executar a aplicação

Na raiz do repositório, em um terminal PowerShell, use Python 3.11 ou superior; os comandos abaixo selecionam a versão 3.11. Se usar outra versão compatível, troque `-3.11` por ela nos comandos com `py`. O ambiente virtual é recomendado para isolar as dependências, mas é opcional. Escolha uma das formas abaixo.

**Com ambiente virtual (recomendado):**

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\.venv\Scripts\python.exe -m flask --app backend.app run
```

**Sem ambiente virtual:**

```powershell
py -3.11 -m pip install -r backend/requirements.txt
py -3.11 -m flask --app backend.app run
```

Use o mesmo Python nos dois comandos. Sem ambiente virtual, as dependências são instaladas globalmente e podem afetar outros projetos.

Abra [http://127.0.0.1:5000](http://127.0.0.1:5000), preencha o formulário e clique em **Prever**. O Flask serve a página e usa o arquivo `modelo_treinado/modelo_treinado.joblib` já incluído no repositório.

- `backend/app.py` serve o formulário e recebe os nove campos numéricos em `POST /predict`. Retorna `prediction`, `label` e `probability` (probabilidade estimada da classe prevista, entre 0 e 1) em JSON. Entradas inválidas retornam HTTP 400 e um campo `error`.
- `frontend/` contém a página, os estilos e o código que envia o formulário e exibe a classe prevista.
- `modelo_treinado/` contém o notebook, o modelo salvo e as versões das bibliotecas de treinamento.

A classe `0` significa “Sem indicativo de diabetes” e a classe `1` significa “Indicativo de pré-diabetes ou diabetes”. O IMC aceito vai de 12 a 98, intervalo observado nos dados. O modelo salvo usa a mesma codificação binária para todos os valores válidos de idade e saúde geral. Por isso, variar apenas esses dois campos produz a mesma previsão. [Base de dados CDC Diabetes Health Indicators](https://archive.ics.uci.edu/dataset/891/cdc%2Bdiabetes%2Bhealth%2Bindicators)

## Testes

```powershell
.\.venv\Scripts\python.exe -m unittest -v
```

Sem ambiente virtual, execute `py -3.11 -m unittest -v`.
