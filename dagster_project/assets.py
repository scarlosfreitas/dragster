from dagster import asset

@asset
def minha_primeira_rotina():
    """Uma rotina Python simples que pode ser expandida para LangChain"""
    dados = {"status": "sucesso", "projeto": "Argus"}
    print("Executando lógica em Python...")
    return dados