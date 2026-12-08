CATALOGO = {
    "agentes_sin_sponsor": {
        "descripcion": "Agentes no retirados que no tienen ningún sponsor activo",
        "sql": """
            SELECT agent_id, agent_name, agent_platform
            FROM dbo.v_agent_ownership
            WHERE active_sponsors = 0
            ORDER BY agent_id
        """,
    },
    "agentes_sin_owner": {
        "descripcion": "Agentes no retirados que no tienen ningún owner activo",
        "sql": """
            SELECT agent_id, agent_name, agent_platform
            FROM dbo.v_agent_ownership
            WHERE active_owners = 0
            ORDER BY agent_id
        """,
    },
}