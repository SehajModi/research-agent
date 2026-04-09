# 🔍 Research Agent

An AI-powered research agent that intelligently decides whether to search the web or answer from its own knowledge — built with Groq's LLaMA model and deployed on Streamlit Cloud.

---

## 🌐 Live Demo
https://research-agent-tbzphh34ixvq63srjjmu74.streamlit.app/

---

## 💡 What It Does

- Automatically decides whether a question needs a web search or can be answered from knowledge
- Searches the web in real time using DuckDuckGo for current events, news, and live data
- Shows source cards so you can see where the answer came from
- Displays a status pill — "Searched the web" or "Answered from knowledge"
- Clean Claude-inspired dark UI with conversation history in the sidebar

---

## 🧠 How the Agent Decides

```
User asks question
       ↓
LLM decides: SEARCH or ANSWER?
       ↓
SEARCH → DuckDuckGo → LLM summarizes results
ANSWER → LLM answers directly from knowledge
       ↓
Response shown with source cards (if searched)
```

---

## 🛠 Tech Stack

- Python
- [Groq API](https://console.groq.com) — LLaMA 3.1 8B Instant
- [DuckDuckGo Search](https://pypi.org/project/duckduckgo-search/) — free, no API key needed
- Streamlit — UI and deployment
- python-dotenv — secure API key management

---

## 🎨 Design

Claude-inspired dark UI with orange accents, minimal borders, and clean typography. Features a sidebar with recent searches, status pills showing the agent's decision, and source cards for web results.

---

## 🚀 Run Locally

1. Clone the repo
   ```bash
   git clone https://github.com/SehajModi/research-agent.git
   cd research-agent
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Create your `.env` file
   ```bash
   cp .env.example .env
   ```
   Add your Groq API key from https://console.groq.com

4. Run the app
   ```bash
   python -m streamlit run app.py
   ```

---

## 💬 Example Questions

| Question | Agent Decision |
|----------|---------------|
| What are the latest AI news today? | 🌐 Searches web |
| What is a Python decorator? | 💡 Own knowledge |
| Best LLM frameworks in 2025? | 🌐 Searches web |
| Explain RAG in simple terms | 💡 Own knowledge |

---

## 📚 What I Learned

- Building decision-making AI agents without heavy frameworks
- Real-time web search integration with DuckDuckGo
- Structuring multi-step AI pipelines (decide → search → summarize)
- Custom dark theme UI in Streamlit with CSS injection
- Handling tool selection logic in an LLM pipeline

---
