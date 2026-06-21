# LangChain Agent Learning

A comprehensive guide to building LLM applications with **LangChain** - covering chains, orchestration, and ReAct agents with database integration.

## 🎯 Overview

This project demonstrates practical implementations of LangChain concepts, progressing from basic LLM interactions to advanced agent-based systems with database integration. Perfect for learning how to build production-ready LLM applications.

## 📁 Project Structure

```
├── ch1/                    # Fundamentals
│   ├── llm_call.ipynb     # Basic LLM interactions
│   └── messages.ipynb     # Message handling and formatting
│
├── ch2/                    # Chain Concepts
│   ├── chain1.ipynb       # Introduction to chains
│   ├── conditional_chain.ipynb  # Conditional branching in chains
│   └── parallelchain.ipynb      # Parallel execution patterns
│
├── ch3/                    # Advanced Agents
│   ├── demo.py            # Demonstration script
│   ├── init_db.py         # Database initialization
│   ├── ReAct_agent_intro.ipynb    # ReAct agent fundamentals
│   ├── ReAct_DB_Agent.ipynb       # Database-integrated agents
│   └── SalesDB/           # Sample database
│
├── main.py                # Application entry point
├── pyproject.toml         # Project configuration
└── requirements.txt       # Python dependencies
```

## 🚀 Features

- **LLM Integration**: Direct interactions with Large Language Models using LangChain
- **Chain Orchestration**: Build simple to complex chains with conditional and parallel execution
- **ReAct Agents**: Implement reasoning and acting agents for task automation
- **Database Integration**: Connect agents to databases for dynamic context and actions
- **Multiple LLM Providers**: Support for Ollama, OpenAI, and Groq

## 📋 Prerequisites

- Python 3.13+
- pip or poetry package manager
- Access to LLM model (Ollama, OpenAI key, or Groq API key)

## 💻 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/langchain-agent-learning.git
cd langchain-agent-learning
```

2. **Create a virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your API keys if needed
```

## 🎓 Learning Path

### Chapter 1: Fundamentals
- Start with `ch1/llm_call.ipynb` to understand basic LLM interactions
- Explore `ch1/messages.ipynb` to learn message formatting and history management

### Chapter 2: Chains
- Learn chain basics in `ch2/chain1.ipynb`
- Master conditional routing in `ch2/conditional_chain.ipynb`
- Implement parallel operations in `ch2/parallelchain.ipynb`

### Chapter 3: Agents & Databases
- Get started with `ch3/ReAct_agent_intro.ipynb`
- Build database-connected agents in `ch3/ReAct_DB_Agent.ipynb`
- Run demonstrations with `python ch3/demo.py`

## 🛠️ Quick Start

```python
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# Initialize LLM
llm = ChatOllama(model="llama3")

# Create a simple chain
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("user", "{input}")
])

chain = prompt | llm
response = chain.invoke({"input": "Hello!"})
print(response)
```

## 📦 Dependencies

Key packages used:
- **langchain** - Core LangChain framework
- **langchain-core** - Core abstractions and interfaces
- **langchain-community** - Community integrations
- **langchain-ollama** - Ollama LLM support
- **langchain-groq** - Groq API support
- **openai** - OpenAI models support
- **python-dotenv** - Environment variable management
- **wikipedia** - Wikipedia search integration

## 🔧 Configuration

### Using Different LLM Providers

**Ollama (Local)**
```python
from langchain_ollama import ChatOllama
llm = ChatOllama(model="llama3")
```

**OpenAI**
```python
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model="gpt-4")
```

**Groq**
```python
from langchain_groq import ChatGroq
llm = ChatGroq(model="mixtral-8x7b-32768")
```

## 📚 Resources

- [LangChain Documentation](https://python.langchain.com)
- [ReAct Agents Paper](https://arxiv.org/abs/2210.03629)
- [Ollama Models](https://ollama.ai)

## 💡 Use Cases

- Building chatbots with context awareness
- Automating multi-step tasks with agents
- Creating RAG (Retrieval Augmented Generation) systems
- Database query automation
- Document analysis and summarization

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add new examples or notebooks
- Improve documentation
- Fix bugs and issues
- Share your implementations

## 📄 License

MIT License - feel free to use this project for learning and commercial purposes.

## 📧 Support

For questions and discussions, please open an issue or reach out to the community.

---

**Happy Learning!** 🎉
