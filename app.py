import streamlit as st
from groq import Groq
from duckduckgo_search import DDGS
from dotenv import load_dotenv
import os

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Research Agent", page_icon="🔍", layout="wide")

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ── Session state ──
if "messages" not in st.session_state:
    st.session_state.messages = []
if "show_suggestions" not in st.session_state:
    st.session_state.show_suggestions = True

# ── Functions ──
def search_web(query):
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=4))
        if not results:
            return [], "No results found."
        formatted = ""
        for r in results:
            formatted += f"- {r['title']}: {r['body']}\n"
        return results[:3], formatted
    except Exception as e:
        return [], str(e)

def needs_search(question):
    decision = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": f"""A user asked: "{question}"
Do you need to search the web for current/live info to answer this?
Reply ONLY with "SEARCH" or "ANSWER".
- SEARCH: recent news, current events, live data, latest releases, prices
- ANSWER: general knowledge, concepts, definitions, programming help"""}]
    ).choices[0].message.content.strip()
    return "SEARCH" in decision

def get_answer(question, search_results=None):
    if search_results:
        prompt = f"""The user asked: "{question}"
Web search results:
{search_results}
Give a clear, well-structured answer based on these results."""
    else:
        prompt = f"Answer this clearly and concisely: {question}"
    return client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    ).choices[0].message.content

# ── Layout ──
col_sidebar, col_main = st.columns([1, 3.5])

# ── Sidebar ──
with col_sidebar:
    st.markdown("""
    <div class="sidebar">
      <div class="sidebar-logo">
        <div class="logo-icon">
          <svg width="14" height="14" viewBox="0 0 14 14" fill="none">
            <circle cx="7" cy="7" r="4" stroke="#fff" stroke-width="1.5"/>
            <path d="M7 1v2M7 11v2M1 7h2M11 7h2" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <span class="logo-text">Research</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("+ New research", key="new_chat"):
        st.session_state.messages = []
        st.session_state.show_suggestions = True
        st.rerun()

    if st.session_state.messages:
        st.markdown('<div class="sidebar-label">Recent</div>', unsafe_allow_html=True)
        user_msgs = [m for m in st.session_state.messages if m["role"] == "user"]
        for msg in user_msgs[-5:]:
            truncated = msg["content"][:30] + "..." if len(msg["content"]) > 30 else msg["content"]
            st.markdown(f'<div class="chat-item">{truncated}</div>', unsafe_allow_html=True)

# ── Main ──
with col_main:
    st.markdown("""
    <div class="topbar">
      <div class="model-pill">
        <div class="model-dot"></div>
        LLaMA 3.1 · Groq
      </div>
      <div class="tool-badge">
        <svg width="10" height="10" viewBox="0 0 10 10" fill="none">
          <circle cx="5" cy="5" r="3.5" stroke="currentColor" stroke-width="1.2"/>
          <path d="M5 1v1.5M5 7.5V9M1 5h1.5M7.5 5H9" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/>
        </svg>
        Web search enabled
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Welcome ──
    if not st.session_state.messages:
        st.markdown("""
        <div class="welcome">
          <div class="welcome-icon">
            <svg width="28" height="28" viewBox="0 0 28 28" fill="none">
              <circle cx="14" cy="14" r="8" stroke="#cc785c" stroke-width="2"/>
              <path d="M14 2v4M14 22v4M2 14h4M22 14h4" stroke="#cc785c" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </div>
          <div class="welcome-title">Research Agent</div>
          <div class="welcome-sub">Ask me anything — I'll search the web or answer from knowledge, whichever is best.</div>
        </div>
        """, unsafe_allow_html=True)

    # ── Messages ──
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"""
            <div class="msg-row user">
              <div class="avatar user">S</div>
              <div class="bubble user">{msg["content"]}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            status_html = ""
            if msg.get("used_search"):
                status_html = '<div class="status-pill searching">🌐 Searched the web</div>'
            else:
                status_html = '<div class="status-pill">💡 Answered from knowledge</div>'

            sources_html = ""
            if msg.get("sources"):
                sources_html = '<div class="source-cards">'
                for s in msg["sources"]:
                    title = s.get("title", "Source")[:60]
                    body = s.get("body", "")[:120]
                    sources_html += f'<div class="source-card"><div class="source-title">{title}</div>{body}</div>'
                sources_html += '</div>'

            st.markdown(f"""
            <div class="msg-row">
              <div class="avatar ai">R</div>
              <div class="bubble ai">
                {status_html}
                <div class="bubble-text">{msg["content"]}</div>
                {sources_html}
              </div>
            </div>
            """, unsafe_allow_html=True)

    # ── Suggestions ──
    if st.session_state.show_suggestions and not st.session_state.messages:
        suggestions = [
            "Latest AI news today",
            "What is a Python decorator?",
            "Best LLM frameworks 2025",
            "Explain RAG in simple terms"
        ]
        cols = st.columns(len(suggestions))
        for i, sug in enumerate(suggestions):
            with cols[i]:
                if st.button(sug, key=f"sug_{i}"):
                    st.session_state.show_suggestions = False
                    st.session_state.temp_question = sug
                    st.rerun()

    # ── Input ──
    st.markdown('<div class="input-area">', unsafe_allow_html=True)
    input_col, btn_col = st.columns([6, 1])
    with input_col:
        question = st.text_input("", placeholder="Ask me anything...",
                                  label_visibility="collapsed", key="question_input")
    with btn_col:
        send = st.button("Search →", key="send_btn")
    st.markdown('</div>', unsafe_allow_html=True)

    # ── Handle temp question from suggestion ──
    if "temp_question" in st.session_state:
        question = st.session_state.temp_question
        del st.session_state.temp_question
        send = True

    # ── Process question ──
    if send and question and question.strip():
        st.session_state.messages.append({"role": "user", "content": question})
        st.session_state.show_suggestions = False

        with st.spinner("🤔 Thinking..."):
            is_search = needs_search(question)

            if is_search:
                with st.spinner("🌐 Searching the web..."):
                    sources, search_text = search_web(question)
                answer = get_answer(question, search_text)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "used_search": True,
                    "sources": sources
                })
            else:
                answer = get_answer(question)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "used_search": False,
                    "sources": []
                })

        st.rerun()
