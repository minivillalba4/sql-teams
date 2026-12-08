from agent_framework.foundry import FoundryChatClient
from azure.identity.aio import DefaultAzureCredential
from src.foundry_config import FOUNDRY_PROJECT_ENDPOINT,FOUNDRY_MODEL

credential=DefaultAzureCredential()

client=FoundryChatClient(
    project_endpoint=FOUNDRY_PROJECT_ENDPOINT,
    model=FOUNDRY_MODEL,
    credential=credential
)