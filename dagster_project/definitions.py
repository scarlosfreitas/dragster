from dagster import Definitions, define_asset_job, ScheduleDefinition
from .assets import busca_gran, busca_fcc_linkarquivo, busca_fcc_publicacao, busca_cebraspe, busca_cebraspe_novos
from .assets import enviar_telegram

# Job que encadeia os dois assets em sequência
busca_noticias_job = define_asset_job(
    name="busca_noticias_job",
    selection=["busca_gran","busca_fcc_linkarquivo", "busca_fcc_publicacao", "busca_cebraspe", "busca_cebraspe_novos"],
    description="Busca Noticias Job",
    hooks={enviar_telegram}
)

agendamento_busca = ScheduleDefinition(
    job=busca_noticias_job,
    cron_schedule="*/15 * * * *",   # A cada 10 minutos
    name="agendamento_busca",
)

defs = Definitions(
    assets=[busca_gran, busca_fcc_linkarquivo, busca_fcc_publicacao, busca_cebraspe, busca_cebraspe_novos],
    jobs=[busca_noticias_job],
    schedules=[agendamento_busca],
)