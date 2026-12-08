from mssql_python import connect
from src.sql_config import SQL_SERVER, SQL_DATABASE, SQL_USER, SQL_PASSWORD
import json


def abrir_conexion():
    return connect(
        server=SQL_SERVER,
        database=SQL_DATABASE,
        uid=SQL_USER,
        pwd=SQL_PASSWORD,
        encrypt="yes",
        trustservercertificate="yes",
    )
#Para probar si la conexion funciona
""""
conn=abrir_conexion()
cursor=conn.cursor()
cursor.execute("SELECT * FROM dbo.v_agent_ownership ORDER BY agent_id;")

columnas= []
for col in cursor.description:
    columnas.append(col[0])

filas=cursor.fetchall()
conn.close()


resultado=[]
for fila in filas:
    resultado.append(dict(zip(columnas,fila)))

for fila in resultado:
    print(fila)
"""