# main.py
import sys
import os

# Adiciona a pasta src ao sys.path
sys.path.append(os.path.abspath("src"))

# Importa funções de cada camada
from ingestions.bronze_ingestion import ingest_bronze
from transformations.silver import transformar_silver
from gold.gold_pipeline import gerar_gold

if __name__ == "__main__":
    print(" Iniciando pipeline...")

    # 1️ - Bronze
    print("\n🔹 Executando Bronze")
    ingest_bronze()
    print("✔ Bronze finalizado!")

    # 2️ - Silver
    print("\n🔹 Executando Silver")
    transformar_silver()
    print("✔ Silver finalizado!")

    # 3️ - Gold + relatórios
    print("\n🔹 Executando Gold")
    gerar_gold()
    print("✔ Gold finalizado!")

    print("\n🚀 Pipeline completo!")
