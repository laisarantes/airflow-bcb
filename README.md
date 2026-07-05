# 💱 Pipeline ETL de Cotações do Banco Central com Apache Airflow

## 📖 Sobre o projeto

Este projeto tem como objetivo desenvolver um pipeline ETL utilizando **Apache Airflow** para automatizar a extração, transformação e carga (ETL) de dados de cotações do Banco Central do Brasil.

O pipeline consome dados de uma API pública, realiza o tratamento das informações com **Pandas** e armazena os resultados em um banco de dados **PostgreSQL**, tudo orquestrado pelo **Apache Airflow** executando em containers Docker.

Este projeto está sendo desenvolvido como parte dos meus estudos em **Engenharia de Dados**, com foco em boas práticas de organização, orquestração de pipelines e processamento de dados.

---

# 🚧 Status do projeto

**Em desenvolvimento**

## ✅ Funcionalidades implementadas

* Estrutura profissional do projeto
* Ambiente Docker com Docker Compose
* Apache Airflow
* PostgreSQL
* Pipeline ETL
* Extração de dados de API pública
* Transformação dos dados utilizando Pandas
* Carga dos dados no PostgreSQL
* Organização modular (`extract`, `transform` e `load`)
* TaskFlow API (`@dag` e `@task`)
* Logging das etapas do pipeline

## 🔄 Próximas implementações

* Testes automatizados com Pytest
* Validação da qualidade dos dados
* Dashboard no Power BI
* Monitoramento do pipeline
* Melhor tratamento de exceções
* Documentação técnica da DAG
* Novos pipelines consumindo outras APIs públicas

---

# 🎯 Objetivos

* Construir um pipeline ETL completo.
* Automatizar a ingestão de dados.
* Aplicar conceitos de Engenharia de Dados.
* Utilizar Apache Airflow para orquestração.
* Armazenar dados em PostgreSQL.
* Aplicar boas práticas de organização de projetos.

---

# 🏗 Arquitetura

```text
Banco Central (API)
        │
        ▼
    Extract
        │
        ▼
   Transform
        │
        ▼
 PostgreSQL
        │
        ▼
 Apache Airflow
```

---

# ⚙️ Tecnologias utilizadas

* Python 3.11
* Apache Airflow
* PostgreSQL
* Docker
* Docker Compose
* Pandas
* Requests
* Psycopg2

---

# 📂 Estrutura do projeto

```text
airflow-bcb/
│
├── dags/
│   └── cotacoes_bcb.py
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── __init__.py
│
├── data/
├── notebooks/
├── logs/
├── plugins/
├── config/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── LICENSE
```

---

# 🔄 Pipeline ETL

## Extract

Responsável por consumir a API do Banco Central e realizar a extração dos dados.

### Principais atividades

* Requisição HTTP
* Tratamento de erros
* Validação da resposta
* Retorno dos dados para o Airflow

---

## Transform

Responsável pelo tratamento dos dados utilizando Pandas.

### Transformações realizadas

* Conversão para DataFrame
* Conversão dos tipos das colunas
* Padronização dos dados
* Inclusão da data de processamento

---

## Load

Responsável por persistir os dados no PostgreSQL utilizando `PostgresHook`.

---

# 🚀 Como executar

## Clonar o projeto

```bash
git clone <URL_DO_REPOSITORIO>
```

## Entrar na pasta

```bash
cd airflow-bcb
```

## Construir a imagem

```bash
docker compose build
```

## Inicializar o Airflow

```bash
docker compose up airflow-init
```

## Subir os containers

```bash
docker compose up -d
```

## Acessar o Airflow

```
http://localhost:8080
```

Usuário:

```
airflow
```

Senha:

```
airflow
```

---

# 📦 Dependências

* pandas
* requests
* psycopg2-binary
* apache-airflow-providers-postgres

---

# 📚 Conceitos praticados

* Engenharia de Dados
* ETL
* Apache Airflow
* TaskFlow API
* Docker
* Docker Compose
* PostgreSQL
* APIs REST
* Pandas
* Logging
* Organização modular de projetos

---

# 📌 Roadmap

* [x] Estrutura do projeto
* [x] Docker Compose
* [x] Dockerfile
* [x] Configuração do Airflow
* [x] Pipeline ETL
* [x] Extração dos dados
* [x] Transformação dos dados
* [x] Carga no PostgreSQL
* [ ] Testes automatizados (Pytest)
* [ ] Dashboard no Power BI
* [ ] Monitoramento
* [ ] CI/CD
* [ ] Documentação técnica

---

# 👩‍💻 Autora

**Laís Arantes**

Projeto desenvolvido para fins de estudo e prática em Engenharia de Dados utilizando Python, Apache Airflow, Docker e PostgreSQL.
