import sqlglot
from sqlglot import exp
import sqlglot.errors
from src.sql_config import VISTAS_PERMITIDAS

vistas_minusculas=set()
for v in VISTAS_PERMITIDAS:
    vistas_minusculas.add(v.lower())

def validar_sql(sql):
    try:
        sentencias=sqlglot.parse(sql=sql,read="tsql") #"tsql" es SQL server
    except sqlglot.errors.ParseError:
        return "La consulta no es un SQL valido"

    sentencias_totales=[]
    for i in sentencias:
        if i is not None:
            sentencias_totales.append(i)

    if len(sentencias_totales) != 1:
        return("Envía solo una consulta a la vez")

    
    consulta=sentencias_totales[0]
    if not isinstance(consulta,exp.Query):
        return "Solo se permiten consultas de lectura (SELECT)."
    if consulta.find(exp.Into):
        return "No se permite select...INTO"
    if consulta.find(exp.With):
        return "No se permite usar With. Usa una subconsulta en su lugar"

    tablas=list(consulta.find_all(exp.Table))
    if not tablas:
        return "La consulta debe leer al menos una vista permitida"
    for t in tablas:
        if t.name.lower() not in vistas_minusculas or (t.db and t.db.lower() != "dbo") or t.catalog:
            return f"No puedes usar '{t.sql(dialect='tsql')}'. Vistas permitidas: {sorted(VISTAS_PERMITIDAS)}"

    return None