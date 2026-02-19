# Projeto Jira – Pipeline de SLA

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/pandas-2.0%2B-green)
![Azure](https://img.shields.io/badge/azure-storage-blue)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## 📝 Descrição do Projeto
Este projeto tem como objetivo processar dados de chamados do Jira e calcular o **SLA de resolução por chamado**, entregando uma camada Gold com informações consolidadas e relatórios agregados.  
O pipeline segue a **Arquitetura Medallion** (Bronze → Silver → Gold) e garante que apenas dados consistentes e relevantes sejam utilizados para a geração de insights.

---

## 📂 Estrutura do Projeto

```text
Projeto_Jira/
│
├─ main.py                    # Script principal para executar o pipeline
├─ requirements.txt           # Dependências do projeto
├─ README.md                  # Este arquivo
│
├─ data/
│  ├─ bronze/                 # Dados brutos JSON
│  ├─ silver/                 # Dados tratados e padronizados (Parquet)
│  └─ gold/                   # Dados consolidados e relatórios finais
│
└─ src/
   ├─ ingestions/
   │  └─ bronze_ingestion.py  # Ingestão de dados brutos JSON
   ├─ transformations/
   │  └─ silver.py            # Transformação de dados brutos para Silver
   └─ gold/
      ├─ sla_calculation.py   # Funções de cálculo de SLA e Horas Úteis
      └─ gold_pipeline.py     # Processamento Silver → Gold e relatórios

🚀 Como Executar o Projeto
Siga os passos abaixo para configurar o ambiente e rodar o pipeline:

1. Configuração do Ambiente
Crie um ambiente virtual Python:
Bash
python -m venv venv
Ative o ambiente:

•	Windows: venv\Scripts\activate
•	Linux/Mac: source venv/bin/activate

2. Instalação de Dependências

Instale as bibliotecas necessárias:
Bash
pip install -r requirements.txt

3. Execução

Inicie o processamento dos dados:
Bash
python main.py
________________________________________
📂 Saídas Geradas

Os arquivos processados são armazenados conforme a estrutura abaixo:
•	Arquivo Silver: data/silver/jira_silver.parquet
•	Arquivo Gold: data/gold/sla_por_chamado.parquet

•	Relatórios (CSV):
o	data/gold/sla_medio_por_analista.csv
o	data/gold/sla_medio_por_tipo.csv
________________________________________
⚙️ Arquitetura do Pipeline

O projeto utiliza a Medallion Architecture, organizando os dados em três camadas de maturidade:
•	Bronze: Ingestão dos dados brutos do Jira em formato JSON, preservando a origem sem alterações.
•	Silver: Limpeza e padronização. Inclui a explosão de listas aninhadas (assignee, timestamps), conversão de tipos de data e remoção de registros inconsistentes.
•	Gold: Camada de negócio. Cálculo de SLA em horas úteis, aplicação de regras de feriados e geração de agregados.
________________________________________
📈 Lógica de Cálculo do SLA

O SLA esperado é determinado pela prioridade do chamado:
Prioridade	SLA Esperado (Horas)
High	   24
Medium	72
Low	   120

Regras de Negócio:
•	Horas Úteis: O tempo de resolução ignora fins de semana e feriados nacionais.
•	Cálculo: SLA Atendido = tempo_resolucao_horas_uteis <= sla_esperado.
•	Filtro: Apenas chamados com status Done ou Resolved são contabilizados.
________________________________________
📊 Dicionário de Dados (Camada Gold)

Tabela: sla_por_chamado
Coluna	Tipo	Descrição
issue_id	string	Identificador único do chamado
issue_type	string	Tipo (Bug, Task, Story, etc.)
assignee_name	string	Nome do analista responsável
assignee_email	string	Email do analista
status	string	Status (Done, Resolved)
priority	string	Prioridade (High, Medium, Low)
created_at	datetime	Data/hora de abertura
resolved_at	datetime	Data/hora de resolução
sla_esperado	int	Meta de SLA em horas
tempo_resolucao_horas_uteis	int	Tempo gasto em horas úteis
sla_atendido	bool	Indicador se a meta foi cumprida

Relatórios Agregados

SLA Médio por Analista

•	assignee_name: Nome do analista.
•	quantidade_chamados: Total de chamados resolvidos.
•	sla_medio: Média de horas úteis de resolução.

SLA Médio por Tipo

•	issue_type: Tipo do chamado.
•	quantidade_chamados: Total de chamados por tipo.
•	sla_medio: Média de horas úteis de resolução por tipo.
________________________________________
🛠️ Ferramentas e Dependências

As principais tecnologias utilizadas são:
•	Pandas: Manipulação e transformação de dados.
•	Azure Identity & Storage Blob: Autenticação e integração com Cloud.
•	Python-dotenv: Gerenciamento de segredos e variáveis de ambiente.
•	Requests: Coleta de dados via API do Jira.

