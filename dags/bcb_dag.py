from airflow.decorators import dag, task
from datetime import datetime

from extract_data import extract_data
from transform_data import transform_data
from src.load import load_data

@dag(
    dag_id="cotacoes_bcb",
    description="Pipeline ETL para cotações do Banco Central",
    start_date=datetime(2023, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args=default_args,
    tags=["ETL", "Banco Central", "CSV", "PostgreSQL"],
)

def cotacoes_bcb():

    @task
    def extract(ds_nodash=None):
        return extract_data(ds_nodash)

    @task
    def transform(csv):
        return transform_data(csv)

    @task
    def load(df):
        load_data(df)

    csv = extract()
    df = transform(csv)
    load(df)

dag = cotacoes_bcb()


