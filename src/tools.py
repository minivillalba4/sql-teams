import json
from typing import Annotated
from pydantic import Field
from agent_framework import tool
from src.catalog import CATALOGO
from src.sql_client import abrir_conexion
import mssql_python
from src.validador import validar_sql
from src.sql_config import VISTAS_PERMITIDAS, MAX_FILAS, TIMEOUT_SEGUNDOS

consultas_disponibles=""
for clave, consulta in CATALOGO.items():
    consultas_disponibles += f"\n- {clave}: {consulta['descripcion']}"
    
@tool(description=f"""
Ejecuta una consulta predefinida sobre la base de gobernanza y devuelve las filas en JSON.
Consultas disponibles:{consultas_disponibles}
""")
def consultar_catalogo(
        nombre:Annotated[str,Field(description="Nombre exacto de una consulta del catálogo")]
)->str:
    print(f"[tool] consultar_catalogo: {nombre}")
    if nombre not in CATALOGO:
        return f"no existe la consulta {nombre}. Disponibles: {list(CATALOGO)}"

    with abrir_conexion() as conn:
        cursor=conn.cursor()
        cursor.execute(CATALOGO[nombre]["sql"])

        columnas=[]
        for col in cursor.description:
            columnas.append(col[0])

        filas=cursor.fetchall()

    resultado=[]
    for fila in filas:
        resultado.append(dict(zip(columnas,fila)))

    return json.dumps(resultado, ensure_ascii=False, default=str)



@tool(description=f"""
Ejecuta una consulta SELECT escrita por ti sobre la base de gobernanza y devuelve las filas en JSON.
Úsala solo si ninguna consulta de consultar_catalogo responde a la pregunta.
Solo puedes leer estas vistas del esquema dbo: {sorted(VISTAS_PERMITIDAS)}.
Una sola consulta, sin WITH ni SELECT INTO. Devuelve como máximo {MAX_FILAS} filas.
""")
def consultar_sql(
    sql:Annotated[str,Field(description="Una única consulta SELECT en T-SQL (SQL Server)")]
)->str:
    print(f"[tool] consultar_sql: {sql}") 
    motivo_rechazo=validar_sql(sql=sql)

    if motivo_rechazo:
        return f"La consulta ha sido rechazada por el siguiente motivo: {motivo_rechazo}"
    try:
        with abrir_conexion() as conn:
            conn.timeout=TIMEOUT_SEGUNDOS
            cursor=conn.cursor()
            cursor.execute(sql)


            columnas=[]
            for col in cursor.description:
                columnas.append(col[0])
            #ESTE + 1 SOLO ESTA PARA COMPROBAR SI SE HA RECORTADO LA RESPUESTA O NO
            filas=cursor.fetchmany(MAX_FILAS + 1)

    except mssql_python.Error as e:
        return f"Error de SQL Server {e}"

    #COMPROBAMOS SI SE RECORTA O NO LA RESPUESTA
    recortado=len(filas)>MAX_FILAS
    #UNA VEZ HECHA LA COMPROBACION VOLVEMOS AL VALOR DEFINIDO
    filas=filas[:MAX_FILAS]

    resultado=[]
    for fila in filas:
        resultado.append(dict(zip(columnas,fila)))

    respuesta=json.dumps(resultado,ensure_ascii=False,default=str)

    if recortado:
        respuesta += (
        f"\nAviso: resultado recortado a {MAX_FILAS} filas; hay más. "
        "No calcules totales con estas filas: usa COUNT(*) o añade filtros. "
        "Si respondes con estos datos, dile al usuario que son parciales."
    )
    return respuesta