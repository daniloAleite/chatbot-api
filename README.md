
# chatbot-api

Este projeto é uma **Prova de Conceito (POC)** de uma API de chatbot inteligente. Ele demonstra como construir um agente de IA capaz de raciocinar e usar ferramentas para responder a perguntas, indo além do conhecimento estático de um modelo de linguagem.

O agente utiliza a biblioteca **LangGraph** para orquestrar um fluxo de trabalho que pode:
1.  Analisar a pergunta do usuário.
2.  Decidir se precisa de informações em tempo real.
3.  Se necessário, utilizar a ferramenta de busca **Tavily** para pesquisar na web.
4.  Formular uma resposta final com base nas informações obtidas.

## 🚀 Tecnologias Utilizadas

- **[FastAPI](https://fastapi.tiangolo.com/)**: Framework moderno e de alta performance para criar APIs com Python.
- **[Uvicorn](https://www.uvicorn.org/)**: Servidor ASGI de alta performance para rodar a FastAPI.
- **[LangChain](https://www.langchain.com/)**: Framework para construir aplicações baseadas em modelos de linguagem.
- **[LangGraph](https://langchain-ai.github.io/langgraph/)**: Biblioteca para construir agentes e fluxos de trabalho complexos e com estado.
- **[OpenAI](https://openai.com/)**: Modelo de linguagem (LLM) que funciona como o "cérebro" do agente.
- **[Tavily](https://tavily.com/)**: API de busca otimizada para agentes de IA.

## 📋 Pré-requisitos

Antes de começar, você precisará ter instalado:

- Python 3.11 ou superior.
- Uma chave de API da [OpenAI](https://platform.openai.com/api-keys).
- Uma chave de API da [Tavily](https://tavily.com/api).

## ⚙️ Como Inicializar o Projeto

Siga os passos abaixo para ter a API rodando na sua máquina.

### 1. Clone o Repositório

Primeiro, faça o clone do projeto para o seu ambiente local e acesse o diretório.

```bash
git clone <url-do-seu-repositorio>
cd chatbot-api
```

### 2. Crie e Ative o Ambiente Virtual

É uma boa prática usar um ambiente virtual para isolar as dependências do projeto.

**No Windows (usando PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**No Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as Dependências

Com o ambiente virtual ativo, instale todas as bibliotecas necessárias listadas no arquivo `requirements.txt`.

```bash
pip install -r requirements.txt
```

### 4. Configure as Variáveis de Ambiente

Para manter suas chaves de API seguras, crie um arquivo chamado `.env` na raiz do projeto (no mesmo nível que `README.md` e `src/`).

Dentro do arquivo `.env`, adicione suas chaves:

```env
OPENAI_API_KEY=sua_chave_openai_aqui
TAVILY_API_KEY=sua_chave_tavily_aqui
```

**Importante:** Substitua `sua_chave_openai_aqui` e `sua_chave_tavily_aqui` pelas suas chaves reais.

### 5. Execute a Aplicação

Agora, inicie o servidor de desenvolvimento da FastAPI com o Uvicorn.

```bash
uvicorn src.main:app --reload
```

O servidor estará rodando em `http://127.0.0.1:8000`.

## 📖 Como Usar

Com a API em execução, você pode interagir com ela de duas maneiras principais:

### 1. Pela Documentação Interativa (Recomendado)

Abra seu navegador e acesse a URL:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Você verá uma interface interativa (Swagger UI) onde poderá testar todos os endpoints da API diretamente do navegador.

### 2. Por Requisições HTTP (Exemplo com `curl`)

Você também pode usar ferramentas como `curl`, Postman ou Insomnia para fazer requisições.

**Exemplo de requisição para fazer uma pergunta ao agente:**

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/ask" \
-H "Content-Type: application/json" \
-d '{"request": "Qual é a capital da França?"}'
```

## 📂 Estrutura do Projeto

A organização do projeto foi pensada para facilitar a manutenção e a escalabilidade.

```
chatbot-api/
├── src/                    # Código-fonte principal da aplicação
│   ├── api/                # Lógica da API (rotas, endpoints)
│   │   └── router.py
│   ├── core/               # Configurações globais (ex: carregar .env)
│   │   └── config.py
│   ├── services/           # Lógica de negócio (o "cérebro" do agente)
│   │   └── agent_service.py
│   └── main.py             # Ponto de entrada da aplicação FastAPI
├── venv/                   # Ambiente virtual Python
├── .env                    # Variáveis de ambiente (não commitado)
├── requirements.txt        # Lista de dependências Python
└── README.md               # Este arquivo
```

---
