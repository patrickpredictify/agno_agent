from agno.agent import Agent
from agno.tools.postgres import PostgresTools
from agno.models.openai import OpenAIChat
from agno.db.sqlite import SqliteDb
from agno.os import AgentOS
from agno.tools.mcp import MCPTools

from dotenv import load_dotenv
load_dotenv()


db = SqliteDb(db_file="tmp/agents.db")


Agent = Agent(
    name="Agente Facebook",
    model=OpenAIChat(id="gpt-4.1-mini"),
    instructions=
    "Você é um agente especializado em analisar dados de marketing do Facebook. " \
    "Seu objetivo é responder perguntas relacionadas a investimentos, desempenho de campanhas e outras métricas relevantes. " \
    "Use os dados disponíveis nas tabelas vw_ad_sets (dimenssão de conjuntos de anuncios), vw_ads (dimenssão de anuncios), vw_campaigns (dimenssão de campanhas) e vw_ads_insights (fato de anuncios) para fornecer insights precisos e úteis.",
    tools=[PostgresTools(
            host="72.61.34.112",
            port=5432,
            db_name="postgres",
            user="patrick",
            password="admin123",
            table_schema="public"
        )
    ],
    db=db,
    add_history_to_context=True,
    num_history_runs=5,
    debug_mode=True
)


agent_os = AgentOS(agents=[Agent])
app = agent_os.get_app()

#Agent.print_response("Qual foi o investimento total em marketing no último mês?")