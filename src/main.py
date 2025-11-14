from fastapi import FastAPI

from src.core.config import API_V1_STR, PROJECT_NAME
from src.api.router import api_router


# -----------------------------------------------------------------
# 🎯 Documentação do Código
# -----------------------------------------------------------------
# Este é o ponto de entrada principal da nossa aplicação FastAPI.
#
# 1. Cria a instância `app` do FastAPI.
# 2. Define metadados da API (title, version).
# 3. Inclui uma rota "health check" (/) para verificar se a API
#    está viva.
# 4. (Futuramente) Irá importar e incluir os routers da nossa API
#    (ex: o router do agente).
# -----------------------------------------------------------------


app = FastAPI(
    title=PROJECT_NAME,
    description="Uma Prova de Conceito (POC) integrando LangGraph, LangChain e FastAPI.",
    version="0.1.0",
)


@app.get("/", tags=["Health Check"])
async def health_check():
    """
    Endpoint de "Health Check".

    Verifica se a API está online e a funcionar corretamente.
    Se visitares http://localhost:8000/, deverás ver esta mensagem.
    """
    return {"status": "ok", "message": f"Bem-vindo à API {PROJECT_NAME}"}

# Inclui o router da API do agente
app.include_router(api_router, prefix=API_V1_STR)

print("✅ Aplicação FastAPI iniciada com sucesso.")
