import json
# Correção 1: Usar 'add' para combinar as listas de mensagens no estado
from operator import add
from typing import Annotated, Sequence, TypedDict

from langchain_core.messages import BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI
# Correção 2: Usar o novo pacote e nome para a ferramenta Tavily
from langchain_tavily import TavilySearch
from src.core.config import OPENAI_API_KEY, TAVILY_API_KEY

from langgraph.graph import StateGraph, END
# Correção 3: Importar 'ToolNode' em vez de 'ToolExecutor'
from langgraph.prebuilt import ToolNode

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

# Define a ferramenta de pesquisa Tavily com o novo nome e importação
tavily_tool = TavilySearch(max_results=3, api_key=TAVILY_API_KEY)

# Cria a lista de ferramentas e o nó de ferramentas
tools = [tavily_tool]
tool_node = ToolNode(tools)

# Define o modelo, usando a forma moderna de 'bind_tools'
model = ChatOpenAI(
    temperature=0,
    streaming=True,
    api_key=OPENAI_API_KEY,
).bind_tools(tools)

# O "Estado" é a memória do nosso grafo. É um dicionário que
# é passado de nó em nó. Cada nó pode ler ou escrever neste estado.
# Correção 4: Usar 'add' para que o LangGraph saiba como adicionar novas mensagens à lista


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add]


def should_continue(state: AgentState):
    """
    Nó Condicional (Aresta): Decide o que fazer a seguir.
    Verifica a última mensagem para ver se há chamadas de ferramentas.
    """
    last_message = state["messages"][-1]

    # Se não houver 'tool_calls', o agente terminou.
    if not last_message.tool_calls:
        return "end"

    # Se houver, ele deve continuar para o nó de ferramentas.
    return "continue"


def call_model(state: AgentState):
    """
    Nó de Ação: Chama o LLM (OpenAI).
    """
    messages = state["messages"]
    response = model.invoke(messages)
    return {"messages": [response]}

# A função 'call_tool' foi removida, pois o 'ToolNode' agora cuida dessa lógica.


# Define o grafo de estados do agente
workflow = StateGraph(AgentState)

# Define os nós do grafo
workflow.add_node("agent", call_model)  # Nó que chama o LLM
# Correção 5: Adicionar o nó 'tool_node' em vez de um nó que chama 'call_tool'
workflow.add_node("tools", tool_node)

# Define o ponto de entrada do grafo
workflow.set_entry_point("agent")

# Correção 6: Mudar o nome do método para 'add_conditional_edges' (plural)
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        # Mapear 'continue' para o novo nó 'tools'
        "continue": "tools",
        "end": END,
    },
)

# Depois que o nó "tools" (ferramentas) executa, ele deve
# *sempre* voltar para o nó "agent" para que o LLM possa
# processar o resultado.
workflow.add_edge("tools", "agent")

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
    inputs = {"messages": [HumanMessage(content=resquest)]}

    # .invoke() executa o grafo
    final_output = app_runnable.invoke(inputs)

    # A resposta final que queremos está na *última* mensagem
    final_response = final_output["messages"][-1].content

    print(f"Serviço do agente devolveu a resposta: {final_response}")

    return final_response
