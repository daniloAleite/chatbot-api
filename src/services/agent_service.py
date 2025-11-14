
import json
from operator import itemgetter
from typing import Annotated, Sequence, TypedDict, final
from langchain_core.messages import BaseMessage, FunctionMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langchain_community_tools.tools.tavily_search_results import TavillySearchResults
from src.core.config import OPENAI_API_KEY, TAVILY_API_KEY

from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolExecutor
# -----------------------------------------------------------------
# 🎯 Documentação do Código (Agent Service)
# -----------------------------------------------------------------
# Este módulo contém o "cérebro" da nossa aplicação: o agente
# de IA construído com LangGraph.
#
# O que ele faz:
# 1. Define o "Estado" (AgentState): A memória do nosso agente.
# 2. Define as "Ferramentas" (Tools): O que o agente pode fazer
#    (neste caso, pesquisar na web com Tavily).
# 3. Define os "Nós" (Nodes): As funções que fazem o trabalho
#    (chamar o modelo, executar ferramentas).
# 4. Define as "Arestas" (Edges): A lógica de decisão
#    (o agente deve usar uma ferramenta ou responder?).
# 5. Constrói e Compila o Grafo: Junta tudo num "aplicativo"
#    executável.
# -----------------------------------------------------------------

# Define a ferramenta de pesquisa Tavily
tavily_tool = TavillySearchResults(max_results=3, api_key=TAVILY_API_KEY)

# Cria o executor de ferramentas com a ferramenta Tavily
tools = [tavily_tool]
tool_executor = ToolExecutor(tools)


model = ChatOpenAI(
    temperature=0,
    streaming=True,
    api_key=OPENAI_API_KEY,
).bind_functions(tools)

# O "Estado" é a memória do nosso grafo. É um dicionário que
# é passado de nó em nó. Cada nó pode ler ou escrever neste estado.


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], itemgetter("messages")]


def should_continue(state: AgentState):
    """
    Nó Condicional (Aresta): Decide o que fazer a seguir.

    Verifica a última mensagem no estado:
    - Se for uma 'function_call', o agente quer usar uma ferramenta.
    - Se não for, o agente terminou e quer responder.
    """

    # Pega a última mensagem
    last_message = state["messages"][-1]

    if "function_call" not in last_message.additional_kwargs:
        return "end"

    return "call_tool"


def call_model(state: AgentState):
    """
    Nó de Ação: Chama o LLM (OpenAI).

    Pega na lista de mensagens atual e envia-a para o modelo.
    A resposta do modelo (que pode ser uma resposta final ou
    um pedido de ferramenta) é adicionada ao estado.
    """

    # Pega a lista de mensagens atual
    messages = state["messages"]

    # Chama o modelo com as mensagens
    response = model.invoke(messages)

    # Adiciona a resposta ao estado
    return {"messages": [response]}


def call_tool(state: AgentState):
    """
    Nó de Ação: Executa a ferramenta.

    1. Pega na última mensagem (que contém o 'function_call').
    2. Extrai o nome da ferramenta e os argumentos.
    3. Executa a ferramenta usando o 'tool_executor'.
    4. Devolve a saída da ferramenta como uma 'FunctionMessage'.
    """

    # Pega a última mensagem
    last_message = state["messages"][-1]

    # Extrai o nome da ferramenta e os argumentos
    action = last_message.additional_kwargs["function_call"]

    # Executa a ferramenta
    output = tool_executor.invoke(action)

    # Cria a 'FunctionMessage' com a saída da ferramenta
    function_message = FunctionMessage(
        content=json.dumps(output),
        name=action["name"],
    )

    # Devolve a mensagem da função para ser adicionada ao estado
    return {"messages": [function_message]}


# Define o grafo de estados do agente
workflow = StateGraph(AgentState)

# Define os nós do grafo
workflow.add_node("agent", call_model)  # Nó que chama o LLM
workflow.add_node("action", call_tool)  # Nó que executa a ferramenta

# Define Arrastes Condicionais
workflow.add_conditional_edge(
    # Começa pelo nó do agente
    "agent",
    # Chamaa a função condicional para decidir o próximo nó
    should_continue,
    {
        "continue": "action",  # Se continue, vai para action
        "end": END,  # Se end, termina o grafo
    },
)

# Depois que o nó "action" (ferramenta) corre, ele deve
# *sempre* voltar para o nó "agent" para que o LLM possa
# processar o resultado da ferramenta.
workflow.add_edge("action", "agent")

# .compile() transforma o nosso design num objeto pronto a usar
app_runnable = workflow.compile()


def run_agent_graph(resquest: str):
    """
    Função principal que a nossa API (router) vai chamar.

    Recebe a pergunta do utilizador, executa o grafo LangGraph
    e devolve a resposta final.
    """
    print(f"Serviço do agente a processar a pergunta: {resquest}")

    # Define a entrada inicial para o grafo
    # É uma lista de mensagens, começando com a HumanMessage
    inputs = {"messages": [HumanMessage(content=resquest)]}

    # .invoke() executa o grafo
    # O resultado final ('final_output') conterá o estado completo
    # após a execução.
    final_output = app_runnable.invoke(inputs)

    # A resposta final que queremos está na *última* mensagem
    # da lista de mensagens no estado final.
    final_response = final_output["messages"][-1].content

    print(f"Serviço do agente devolveu a resposta: {final_response}")

    return final_response
