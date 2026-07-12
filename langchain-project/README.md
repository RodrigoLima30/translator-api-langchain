# Translator API com LangChain + FastAPI + OpenAI

Este projeto é uma aplicação profissional de tradução em tempo real, construída com Python, FastAPI, LangChain e a API da OpenAI. Ele oferece uma API REST para tradução, um playground web para testar a aplicação e uma estrutura organizada para evolução futura.

## 🚀 O que a aplicação faz

- Tradução de texto para diferentes idiomas
- Suporte a diferentes tons de resposta: formal, casual e neutro
- API REST com endpoints para tradução simples, batch e streaming
- Interface web interativa para testes rápidos
- Estrutura modular pronta para crescer com Clean Architecture / DDD

## 🧱 Arquitetura do projeto

A estrutura atual foi organizada para facilitar manutenção e evolução:

```text
langchain-project/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── main.py
│   ├── schemas.py
│   ├── services.py
│   └── templates/
│       └── playground.html
├── services/
│   ├── __init__.py
│   ├── chatbot.py
│   └── export_chain.py
├── app.py
├── fastapi_app.py
├── requirements.txt
├── .env.example
└── README.md
```

### Camadas principais

- app/main.py: configuração da aplicação FastAPI e rotas
- app/services.py: camada de serviço para encapsular a lógica de tradução
- app/schemas.py: modelos Pydantic para entrada e saída
- services/chatbot.py: integração com LangChain e OpenAI
- app/templates/playground.html: interface web para testes

## 🛠️ Requisitos

Antes de começar, você precisará de:

- Python 3.10+
- Conta na OpenAI com chave de API
- Ambiente virtual recomendado

## 📦 Instalação

### 1. Clone o repositório

```bash
git clone <seu-repositorio>
cd langchain-project
```

### 2. Crie um ambiente virtual

No Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

Copie o arquivo de exemplo:

```bash
cp .env.example .env
```

No Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Edite o arquivo .env e adicione sua chave:

```env
OPENAI_API_KEY=sua_chave_aqui
OPENAI_MODEL=gpt-4.1-mini
```

## ▶️ Como executar

### 1. Executar a aplicação FastAPI

```bash
uvicorn fastapi_app:app --reload --port 8000
```

### 2. Acessar a interface web

Abra no navegador:

- http://127.0.0.1:8000/playground
- http://127.0.0.1:8000/docs

### 3. Executar o modo interativo no terminal

```bash
python app.py
```

### 4. Executar a demonstração

```bash
python app.py --demo
```

## 🌐 Rotas disponíveis

### Saúde da aplicação

- GET /health

### Tradução simples

- POST /translate

Exemplo de body:

```json
{
  "text": "Olá mundo",
  "language": "Inglês",
  "tone": "formal"
}
```

### Tradução em lote

- POST /batch

Exemplo:

```json
{
  "items": [
    {
      "text": "Bom dia",
      "language": "Inglês",
      "tone": "casual"
    },
    {
      "text": "Merci beaucoup",
      "language": "Português",
      "tone": "neutro"
    }
  ]
}
```

### Streaming

- GET /stream

Exemplo:

```bash
http://127.0.0.1:8000/stream?text=Olá&language=Inglês&tone=formal
```

### Exemplos prontos

- GET /examples

## 🧪 Exemplo de uso em Python

```python
from app.services import TranslationService

service = TranslationService()
result = service.translate("Olá mundo", "Inglês", "formal")
print(result)
```

Ou usando o serviço original:

```python
from services.chatbot import ChatbotService

service = ChatbotService()
print(service.translate("Olá mundo", "Inglês", "formal"))
```

## 🔧 Configuração da OpenAI

O projeto usa a biblioteca LangChain com o modelo da OpenAI. A chave é lida a partir do arquivo .env.

Variáveis suportadas:

```env
OPENAI_API_KEY=sua_chave_aqui
OPENAI_MODEL=gpt-4.1-mini
```

## 🧠 Como funciona internamente

1. O usuário envia um texto, idioma e tom de resposta
2. O serviço monta um prompt com LangChain
3. O modelo da OpenAI processa a resposta
4. O resultado é retornado como texto traduzido

## 📈 Próximos passos recomendados

Algumas melhorias que podem ser feitas no futuro:

- autenticação por API key
- histórico de traduções salvo em banco de dados
- suporte a múltiplos modelos
- painel administrativo
- testes automatizados
- deploy em Docker e cloud

## 🧾 Licença

Este projeto está disponível para fins educacionais e de demonstração.

## 🤝 Contribuição

Pull requests são bem-vindos. Se quiser contribuir:

```bash
git checkout -b feature/minha-melhoria
git commit -m "Adiciona nova funcionalidade"
git push origin feature/minha-melhoria
```

## 📌 Observação

Para usar a aplicação de forma completa, é necessário ter uma chave válida da OpenAI e um ambiente Python configurado corretamente.

raise ValueError("OPENAI_API_KEY não encontrada...")
```

Isso evita que a aplicação tente chamar a API sem autenticação.

## Próximos assuntos para aprender

- Output Parsers
- LCEL
- Runnables
- Memory
- Message History
- Tools
- Agents
- Retrieval
- RAG
- Vector Stores
- Embeddings
- Document Loaders
