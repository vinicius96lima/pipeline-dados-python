# 📊 Pipeline de Dados com Python (Outlook + SQL Server)

## 🚀 Descrição

Este projeto implementa um pipeline de dados automatizado utilizando Python para coletar informações a partir de e-mails do Outlook, realizar o tratamento dos dados e armazená-los em um banco SQL Server.

## 🧠 Objetivo

Automatizar processos manuais de coleta e inserção de dados, reduzindo tempo operacional e aumentando a confiabilidade das informações.

## ⚙️ Tecnologias utilizadas

* Python
* Pandas
* SQL Server
* PyODBC
* PyWin32 (integração com Outlook)

## 🔄 Fluxo do Pipeline

1. Leitura automática de e-mails no Outlook
2. Extração das informações relevantes
3. Tratamento e estruturação dos dados com Pandas
4. Inserção automatizada no SQL Server

## 📁 Estrutura do Projeto

```
pipeline-dados/
 ├── src/
 │    ├── main.py
 │    ├── conexao_outlook.py
 │    ├── conexao_sql.py
 │    ├── insert_sql.py
 │    └── looping_email.py
 │
 ├── requirements.txt
 ├── README.md
 └── .gitignore
```

## ▶️ Como executar

1. Clone o repositório:

```
git clone https://github.com/seu-usuario/pipeline-dados-python.git
```

2. Instale as dependências:

```
pip install -r requirements.txt
```

3. Execute o projeto:

```
python src/main.py
```

## 📊 Resultados

* Redução de processos manuais
* Automatização da ingestão de dados
* Maior eficiência operacional

## 📌 Autor

Vinicius Lima
