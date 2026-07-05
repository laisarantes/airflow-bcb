import logging
import pandas as pd
from io import StringIO
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

COLUMN_NAMES = [
    "data_fechamento",
    "codigo",
    "tipo",
    "descricao",
    "taxa_compra",
    "taxa_venda",
    "paridade_compra",
    "paridade_venda",
]


def create_dataframe(csv_data: str) -> pd.DataFrame:
    logging.info("→ Criando DataFrame a partir do CSV...")

    if not csv_data:
        raise ValueError("O CSV recebido está vazio.")

    df = pd.read_csv(
        StringIO(csv_data),
        sep=";",
        names=COLUMN_NAMES
    )

    logging.info(f"✓ DataFrame criado com {len(df)} registro(s).")

    return df


def convert_data_types(df: pd.DataFrame) -> pd.DataFrame:
    logging.info("→ Convertendo tipos das colunas...")

    df["data_fechamento"] = pd.to_datetime(df["data_fechamento"])

    df["codigo"] = df["codigo"].astype(str)
    df["tipo"] = df["tipo"].astype(str)
    df["descricao"] = df["descricao"].astype(str)

    numeric_columns = [
        "taxa_compra",
        "taxa_venda",
        "paridade_compra",
        "paridade_venda",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    logging.info("✓ Tipos convertidos.")

    return df


def add_processing_date(df: pd.DataFrame) -> pd.DataFrame:
    logging.info("→ Adicionando data de processamento...")

    df["data_processamento"] = datetime.now()

    logging.info("✓ Data de processamento adicionada.")

    return df


def transform(csv_data: str) -> pd.DataFrame:
    logging.info("=== Iniciando transformações ===")

    df = create_dataframe(csv_data)
    df = convert_data_types(df)
    df = add_processing_date(df)

    logging.info("✓ Transformações concluídas.")

    return df
