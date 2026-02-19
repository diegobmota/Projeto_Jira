import pandas as pd
import sys
import os
from src.gold.sla_calculation import (obter_feriados, sla_esperado, calcular_horas_uteis, verificar_sla)

# Adiciona o caminho raiz para conseguir importar a pasta src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

def gerar_gold():

    # 1 - Ler Silver
    df = pd.read_parquet("data/silver/jira_silver.parquet")

    # 2 - Filtrar apenas chamados resolvidos
    df = df[df['status'].isin(['Done', 'Resolved'])]

    # 3 - Obter feriados
    ano = df['created_at'].dt.year.unique()[0]
    feriados = obter_feriados(ano)

    # 4 - Definir SLA esperado
    df['sla_esperado'] = df['priority'].apply(sla_esperado)

    # 5 - Calcular horas úteis
    df['tempo_resolucao_horas_uteis'] = df.apply(
        lambda row: calcular_horas_uteis(row['created_at'], row['resolved_at'], feriados), axis=1
    )

    # 6 - Verificar SLA
    df['sla_atendido'] = df.apply(
        lambda row: 'Sim' if verificar_sla(row['tempo_resolucao_horas_uteis'], row['sla_esperado']) else 'Não',
        axis=1
    )

    # 7 - Criar tabela final Gold com apenas as colunas necessárias
    colunas_gold = [
        'issue_id',
        'issue_type',
        'assignee_name',
        'priority',
        'created_at',
        'resolved_at',
        'tempo_resolucao_horas_uteis',
        'sla_esperado',
        'sla_atendido'
    ]
    df_gold = df[colunas_gold]

    # 8 - Salvar Gold CSV e PARQUET
    df_gold.to_parquet("data/gold/sla_por_chamado.parquet", index=False)
    df_gold.to_csv("data/gold/sla_por_chamado.csv", index=False)
    print("Gold gerado com sucesso 🚀")

    # 9 - Gerar relatórios agregados (opcional)
    # SLA médio por analista
    sla_analista = df.groupby('assignee_name').agg(
        quantidade_chamados=('issue_id', 'count'),
        sla_medio=('tempo_resolucao_horas_uteis', 'mean'),
        sla_violados=('sla_atendido', lambda x: (x=='Não').sum())
    ).reset_index()
    sla_analista.to_csv("data/gold/sla_medio_por_analista.csv", index=False)

    # SLA médio por tipo de chamado
    sla_tipo = df.groupby('issue_type').agg(
        quantidade_chamados=('issue_id', 'count'),
        sla_medio=('tempo_resolucao_horas_uteis', 'mean'),
        sla_violados=('sla_atendido', lambda x: (x=='Não').sum())
    ).reset_index()
    sla_tipo.to_csv("data/gold/sla_medio_por_tipo.csv", index=False)
