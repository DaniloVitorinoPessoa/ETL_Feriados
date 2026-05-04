import requests

url_feriados = "https://brasilapi.com.br/api/feriados/v1/2026"

def extract_datas():
    conection = requests.get(url_feriados)
    datas_feriado = conection.json()
    return datas_feriado