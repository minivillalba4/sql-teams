from agent_framework import Agent
from src.foundry_client import client
from src.foundry_config import RUTA_BASE
from src.tools import consultar_catalogo, consultar_sql

governance_agent=Agent(
    client=client,
    name="governance_agent",
    instructions=(RUTA_BASE/"prompts"/"governance_agent.md").read_text(encoding="utf-8"),
    tools=[consultar_catalogo,consultar_sql]
)