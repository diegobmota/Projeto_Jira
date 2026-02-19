# sla_calculation.py

from datetime import timedelta
import requests

def obter_feriados(ano):
    url = f"https://date.nager.at/api/v3/PublicHolidays/{ano}/BR"
    response = requests.get(url, verify=False)
    dados = response.json()
    return [feriado["date"] for feriado in dados]


def sla_esperado(prioridade):
    if prioridade == "High":
        return 24
    elif prioridade == "Medium":
        return 72
    elif prioridade == "Low":
        return 120
    else:
        return None


def calcular_horas_uteis(inicio, fim, feriados):
    horas = 0
    atual = inicio

    while atual < fim:
        if atual.weekday() < 5 and str(atual.date()) not in feriados:
            horas += 1
        atual += timedelta(hours=1)

    return horas


def verificar_sla(horas_gastas, horas_sla):
    return horas_gastas <= horas_sla
