import asyncio
from src.foundry_client import credential
from src.agents import governance_agent


async def main():
    session = governance_agent.create_session()
    print("Escribe 'salir' para terminar.")
    try:
        while True:
            texto = input("\nTú: ").strip()
            if texto.lower() == "salir":
                break
            if not texto:
                continue
            respuesta = await governance_agent.run(texto, session=session)
            print(f"\nAgente: {respuesta.text}")
    finally:
        await credential.close()


if __name__ == "__main__":
    asyncio.run(main())