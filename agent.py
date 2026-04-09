from groq import Groq
from duckduckgo_search import DDGS
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def search_web(query):
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=4))
    if not results:
        return "No results found."
    formatted = ""
    for r in results:
        formatted += f"- {r['title']}: {r['body']}\n"
    return formatted

def decide_and_answer(question):
    decision_prompt = f"""A user asked: "{question}"
Do you need to search the web for current/live info to answer this?
Reply ONLY with "SEARCH" or "ANSWER".
- SEARCH: recent news, current events, live data, latest releases
- ANSWER: general knowledge, concepts, definitions, programming"""

    decision = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": decision_prompt}]
    ).choices[0].message.content.strip()

    print(f"\n🧠 Decision: {decision}")

    if "SEARCH" in decision:
        print("🌐 Searching the web...\n")
        results = search_web(question)
        final_prompt = f"""The user asked: "{question}"
Web search results:
{results}
Give a clear, well-structured answer based on these results."""
    else:
        print("💡 Answering from knowledge...\n")
        final_prompt = f"Answer this clearly and concisely: {question}"

    answer = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": final_prompt}]
    ).choices[0].message.content

    return answer

def main():
    print("\n🔍 Research Agent")
    print("=" * 45)
    print("Ask me anything — I'll search or use my knowledge.")
    print("Type 'quit' to exit")
    print("=" * 45)

    while True:
        question = input("\n❓ You: ").strip()
        if question.lower() == "quit":
            print("\n👋 Goodbye!")
            break
        if not question:
            continue
        print("\n🤔 Thinking...")
        try:
            answer = decide_and_answer(question)
            print(f"\n✅ Answer:\n{answer}")
        except Exception as e:
            print(f"\n❌ Error: {e}")

main()