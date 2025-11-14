from urllib import response
from fastapi import APIRouter

from src.api.schemas import AGentAskRequest, AgentAskResponse

from src.services.agent_service import run_agent_graph
# -----------------------------------------------------------------
# 🎯 Documentação do Código (Router)
# -----------------------------------------------------------------
# O APIRouter funciona como um "mini-aplicativo" FastAPI.
# Agrupamos todas as rotas/endpoints relacionados ao "agente"
# aqui.
#
# Vantagem: O ficheiro `main.py` fica limpo e apenas "importa"
# este router, mantendo o código organizado.
# -----------------------------------------------------------------

# Cria o router para a API do agente
api_router = APIRouter()


@api_router.post(
    "/ask",
    response_model=AgentAskResponse,
    tags=["Agente de Pesquisa"],
)
async def ask_agent(
    request_data: AGentAskRequest
):
    """
    Endpoint principal para fazer uma pergunta ao agente.

    Recebe uma pergunta no formato AgentAskRequest,
    processa-a (por enquanto, apenas ecoa) e devolve
    uma resposta no formato AgentAskResponse.
    """

    print(F"Recebido pedido de pergunta: {request_data.request}")

    final_response = run_agent_graph(request_data.request)

    # Devolve a resposta formatada como AgentAskResponse
    return AgentAskResponse(response=final_response)
