# ⚡ Text-to-Math Problem Solver & Data Search Assistant

A Streamlit application powered by **LangChain** and **Groq LLMs** that can:
- Solve math problems step by step using **LLMMathChain**
- Search Wikipedia for general knowledge queries
- Perform reasoning tasks with custom prompts
- Provide interactive chat responses inside a Streamlit UI

---

## 🚀 Features
- **[Math Solver](ca://s?q=LangChain_LLMMathChain_explained)**: Uses LangChain’s `LLMMathChain` to parse and evaluate math expressions.
- **[Wikipedia Search](ca://s?q=LangChain_Wikipedia_tool)**: Fetches information using LangChain’s `WikipediaAPIWrapper`.
- **[Reasoning Tool](ca://s?q=LangChain_reasoning_tool)**: Custom prompt chain for logical/step‑by‑step reasoning.
- **[Streamlit UI](ca://s?q=Streamlit_app_for_LangChain)**: Interactive chat interface with sidebar for Groq API key input.

---

## 🛠️ Tech Stack
- **Python 3.10+**
- **Streamlit** for UI
- **LangChain Classic** (`LLMChain`, `LLMMathChain`, `initialize_agent`)
- **Groq LLMs** (`llama-3.1-8b-instant` recommended)
- **WikipediaAPIWrapper** for knowledge search
