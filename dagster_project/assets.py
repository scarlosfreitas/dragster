import time
import requests
import undetected_chromedriver as uc
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from dagster import asset, get_dagster_logger, success_hook
from dagster_project.ultimasnoticias import Noticias, Storage, Telegram

import io
from contextlib import redirect_stdout

# ─────────────────────────────────────────────
#  CONFIGURAÇÕES — edite aqui antes de rodar
# ─────────────────────────────────────────────
TARGET_URL    = "https://example.com"        # URL que será acessada
BOT_TOKEN     = "SEU_BOT_TOKEN_AQUI"        # Token do bot do Telegram
CHAT_ID       = "SEU_CHAT_ID_AQUI"          # ID do chat/canal/grupo
MAX_CHARS     = 4000                         # Limite do Telegram por mensagem
HEADLESS      = True                         # False = abre janela visível
# ─────────────────────────────────────────────


@success_hook
def enviar_telegram(context):
    """Busca Notícias do Cebraspe Novos"""
    logger = get_dagster_logger()

    asset_name = context.step_key
    fonte = asset_name.replace('busca_','')
    
    logger.info(f"Envia Telegram: {fonte}")

    db = Storage(verbose=True)
    tg = Telegram()    
    
    resultados = db.last(5,fonte=fonte,verbose=False)    
    [logger.info(r["txcompleto"]) for r in resultados ]
    tg.envia_resultados(resultados,fonte=fonte)

@asset(hooks={enviar_telegram})
def busca_gran(context) -> str:
    """Busca Notícias do Gran"""
    logger = get_dagster_logger()
    logger.info(f"Inicia a excecução")

    try:
        f = io.StringIO()
        with redirect_stdout(f):
            nav = Noticias(headless=True)
            
            logger.info(f"Busca noticias no Gran")
            for uf in ['sp','mt','pa','df','go','ce']: # 'rn',
                logger.info(f"Busca novidades em GRAN {uf}")
                nav.busca_novidade(fonte="gran", uf=uf, verbose=False)
                print('Busca Gran {}'.format(uf))

        # Saída Capturada
        saida = f.getvalue()
        logger.info(f"Saída capturada das funções: \n{saida}")

    finally:
        nav.driver.quit()

    return "Meu texto"


@asset
def busca_fcc_linkarquivo(context,busca_gran: str) -> str:
    """Busca Notícias do FCC Linkarquivo"""
    logger = get_dagster_logger()
    logger.info(f"Inicia a excecução")

    try:
        f = io.StringIO()
        with redirect_stdout(f):
            nav = Noticias(headless=True)
            
            logger.info(f"Busca novidades em FCC Linkarquivo")
            nav.busca_lista(lista_uf=['go','pi','sp','mt'],fonte='fcc_linkarquivo',verbose=False)

        # Saída Capturada
        saida = f.getvalue()
        logger.info(f"Saída capturada das funções: \n{saida}")

    finally:
        nav.driver.quit()

    return "Meu texto"

@asset
def busca_fcc_publicacao(context,busca_fcc_linkarquivo: str) -> str:
    """Busca Notícias do FCC Publicação"""
    logger = get_dagster_logger()
    logger.info(f"Inicia a excecução")

    try:
        f = io.StringIO()
        with redirect_stdout(f):
            nav = Noticias(headless=True)
            
            logger.info(f"Busca noticias em FCC publicação")
            nav.busca_lista(lista_uf=['go','pi','sp','mt'],fonte='fcc_publicacao',verbose=False)

        # Saída Capturada
        saida = f.getvalue()
        logger.info(f"Saída capturada das funções: \n{saida}")

    finally:
        nav.driver.quit()

    return "Meu texto"

@asset
def busca_cebraspe(context, busca_fcc_publicacao: str) -> str:
    """Busca Notícias do Cebraspe"""
    logger = get_dagster_logger()
    logger.info(f"Inicia a excecução")

    try:
        f = io.StringIO()
        with redirect_stdout(f):
            nav = Noticias(headless=True)
            
            logger.info(f"Busca noticias no CEBRASPE")
            nav.busca_lista(lista_uf=['rn'],fonte='cebraspe',verbose=False)

        # Saída Capturada
        saida = f.getvalue()
        logger.info(f"Saída capturada das funções: \n{saida}")

    finally:
        nav.driver.quit()

    return "Meu texto"

@asset
def busca_cebraspe_novos(context, busca_cebraspe: str) -> str:
    """Busca Notícias do Cebraspe Novos"""
    logger = get_dagster_logger()
    logger.info(f"Inicia a excecução")

    try:
        f = io.StringIO()
        with redirect_stdout(f):
            nav = Noticias(headless=True)
            
            logger.info(f"Busca noticias no CEBRASPE Novos Concursos")
            nav.busca_lista(fonte='cebraspe_novos',verbose=False)

        # Saída Capturada
        saida = f.getvalue()
        logger.info(f"Saída capturada das funções: \n{saida}")

    finally:
        nav.driver.quit()

    return "Meu texto"
