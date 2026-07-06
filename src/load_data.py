from airflow.providers.postgres.hooks.postgres import PostgresHook

def load_data(df, postgres_conn_id="postgres_astro"):

    hook = PostgresHook(postgres_conn_id=postgres_conn_id)

    rows = df.values.tolist()

    hook.insert_rows(
        table="cotacoes",
        rows=rows,
        target_fields=df.columns.tolist(),
        replace=True,
        replace_index=["data_fechamento", "codigo"],
    )
    
    
 