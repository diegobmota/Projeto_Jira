import pandas as pd

# Ler o arquivo Parquet
df_gold = pd.read_parquet("data/gold/sla_por_chamado.parquet")

# Filtrar apenas os chamados que NÃO atenderam o SLA
df_violados = df_gold[df_gold['sla_atendido'] == 'Não']

# Mostrar os primeiros 5 registros violados
print(df_violados.head())
