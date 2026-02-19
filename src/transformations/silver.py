import pandas as pd
import json
import os

def transformar_silver():
    # 1. Carregar JSON (Bronze)
    caminho = "data/bronze/ingestion_date=2026-02-18/jira_raw_161233.json"

    # caminho = r'C:\Users\EQTE\Documents\Projeto_Jira\data\bronze\ingestion_date=2026-02-18\jira_raw_161233.json'
    # bronze_path = "data/bronze/ingestion_date=2026-02-18/jira_raw_161233.json"

    with open(caminho, 'r', encoding='utf-8') as f:
        dados_brutos = json.load(f)

    # 2. DataFrame base (issues)
    df = pd.DataFrame(dados_brutos['issues'])

    # 3. Tratamento de JSON aninhado
    df = df.explode('assignee')
    df = df.explode('timestamps')

    # 4. Extração de campos internos
    df['assignee_name'] = df['assignee'].str.get('name')
    df['assignee_email'] = df['assignee'].str.get('email')

    df['created_at'] = df['timestamps'].str.get('created_at')
    df['resolved_at'] = df['timestamps'].str.get('resolved_at')

    # 5. Limpeza e padronização
    df = df.drop(columns=['assignee', 'timestamps'])
    df = df.rename(columns={'id': 'issue_id'})

    # 6. Conversão e tratamento de datas (Silver)
    df['created_at'] = pd.to_datetime(df['created_at'], errors='coerce', utc=True)
    df['resolved_at'] = pd.to_datetime(df['resolved_at'], errors='coerce', utc=True)

    # 7. Remove a informação de fuso
    df['created_at'] = df['created_at'].dt.tz_localize(None)
    df['resolved_at'] = df['resolved_at'].dt.tz_localize(None)

    # Remove registros sem data de criação
    df = df.dropna(subset=['created_at'])

    # Caminho da camada Silver
    SILVER_PATH = "data/silver/jira_silver.parquet"
    # SILVER_PATH = r'C:\Users\EQTE\Documents\Projeto_Jira\data\silver\jira_silver.parquet'

    os.makedirs(os.path.dirname(SILVER_PATH), exist_ok=True)

    # Salvar em parquet
    df.to_parquet(SILVER_PATH, engine='pyarrow', compression='snappy', index=False)

    print(f"Silver salvo em: {SILVER_PATH}")

    return df  # Opcional, caso queira usar o DataFrame depois
