import os
from dotenv import load_dotenv

load_dotenv()

SQL_SERVER=os.environ["SQL_SERVER"]
SQL_DATABASE=os.environ["SQL_DATABASE"]
SQL_USER=os.environ["SQL_USER"]
SQL_PASSWORD=os.environ["SQL_PASSWORD"]

VISTAS_PERMITIDAS = {"v_account_summary", "v_agent_ownership", "v_agent_role_detail", "v_finding"}
MAX_FILAS = 100
TIMEOUT_SEGUNDOS = 10