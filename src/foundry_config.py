import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

RUTA_BASE=Path(__file__).resolve().parent.parent
FOUNDRY_PROJECT_ENDPOINT=os.environ["FOUNDRY_PROJECT_ENDPOINT"]
FOUNDRY_MODEL=os.environ["FOUNDRY_MODEL"]