from pydantic import BaseModel

# -----------------------------------------------------------------
# 🎯 Documentação do Código (Schemas)
# -----------------------------------------------------------------
# Schemas (ou Pydantic Models) definem a "forma" dos dados da API.
# Eles garantem que:
# 1. A API recebe *exatamente* os dados que espera.
#    (Se alguém enviar um JSON com um campo "question" em vez de
#    "pergunta", o FastAPI devolverá um erro 422 automaticamente).
# 2. A API responde *exatamente* com o formato prometido.
# 3. Os dados são validados (ex: 'pergunta' é uma string).
# 4. A documentação (/docs) é gerada automaticamente com base neles.
# -----------------------------------------------------------------


class AGentAskRequest(BaseModel):
    """ O corpo (JSON) esperado no *pedido* /api/v1/ask """
    request: str


class AgentAskResponse(BaseModel):
    """ O corpo (JSON) devolvido na *resposta* do /api/v1/ask """
    response: str
