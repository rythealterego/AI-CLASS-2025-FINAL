import streamlit as st
import requests
import json
import os
import re

# ---------- LOAD AIU KNOWLEDGE ----------
def load_aiu_text():
    parts = []

    for fname in ["text_only_aiu.txt", "ocr_aiu.txt"]:
        if os.path.exists(fname):
            with open(fname, "r", encoding="utf-8") as f:
                parts.append(f.read().lower())
        else:
            print(f"Warning: {fname} not found")

    return "\n".join(parts)

AIU_TEXT = load_aiu_text()


# ---------- OLLAMA CHAT FUNCTION ----------
def ask_phi3(prompt):
    url = "http://localhost:11434/api/generate"   # This is Ollama's API

    data = {
        "model": "phi3",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=data)

    if response.status_code != 200:
        return f"⚠️ Error contacting Phi3 model: {response.text}"

    result = response.json()
    return result.get("response", "⚠️ No response from model")


# ---------- SEARCH FUNCTION ----------
def search_aiu_documents(query):
    prompt = f"""
You are the official AIU Assistant.

RULES:
- Answer using ONLY the AIU documents below.
- Keep answers short and clear (1–3 sentences).
- DO NOT guess or use external information.
- If the answer is not found, respond exactly:
  "This information is not available in the AIU documents."

AIU Documents:
{AIU_TEXT}

-------------------------------

User question: {query}

Provide the answer now:
"""

    return ask_phi3(prompt)


# ---------- STREAMLIT UI ----------
st.title("📘 AIU Assistant Chatbot (Offline - Phi3 Model)")

st.write("Ask me anything about AIU (orientation booklets, rules, fees, policies, guides, course info)! 😎")

user_input = st.text_input("Type your question:")

if st.button("Ask"):
    if user_input.strip():
        answer = search_aiu_documents(user_input)
        st.markdown("### ✓ Answer:")
        st.write(answer)
    else:
        st.warning("Please enter a question!")
