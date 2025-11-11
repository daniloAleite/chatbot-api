
from json import load
import os
from token import OP

from dotenv import load_dotenv

# Load environment variables from a .env file located two directories up
env_path = os.path.join(os.path.dirname(__file__), '..', '..', '.env')

# Load the .env file
load_dotenv(dotenv_path=env_path)


# -----------------------------------------------------------------
# 🎯 Documentação do Código
# -----------------------------------------------------------------
# Este módulo (config.py) centraliza o carregamento de
# variáveis de ambiente (segredos) a partir do ficheiro .env.
#
# A App NÃO DEVE aceder ao os.getenv() diretamente.
# Ela deve importar estas variáveis a partir daqui.
# Isto torna a gestão de configurações mais fácil e centralizada.
# -----------------------------------------------------------------


# Carregar segredos do ficheiro .env
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError(
        "A variável de ambiente OPENAI_API_KEY não está definida.")

if not TAVILY_API_KEY:
    raise ValueError(
        "A variável de ambiente TAVILY_API_KEY não está definida.")

PROJECT_NAME = "LangGraph e FastAPI"
API_V1_STR = "/api/v1"
