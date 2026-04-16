import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="KB Chat Assistant", page_icon="🤖", layout="centered")
st.title("🤖 Knowledge Base Assistant")
st.caption("Ask questions from your uploaded documents")

# ── Sidebar: Upload Documents ──
with st.sidebar:
    st.header("📁 Upload Documents")
    uploaded_file = st.file_uploader(
        "Upload PDF, DOCX, or TXT",
        type=["pdf", "docx", "txt"]
    )
    if uploaded_file:
        with st.spinner(f"Ingesting {uploaded_file.name}..."):
            response = requests.post(
                f"{API_URL}/upload",
                files={"file": (uploaded_file.name, uploaded_file.getvalue())}
            )
            if response.status_code == 200:
                st.success(f"✅ {uploaded_file.name} ingested!")
            else:
                st.error(f"❌ Upload failed: {response.text}")

    st.divider()
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ── Chat History ──
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            st.caption(f"📄 Sources: {', '.join(msg['sources'])}")

# ── Chat Input ──
if question := st.chat_input("Ask a question about your documents..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                resp = requests.post(
                    f"{API_URL}/ask",
                    json={"question": question},
                    timeout=60
                )
                data = resp.json()
                answer = data.get("answer", "No answer returned.")
                sources = data.get("sources", [])
            except Exception as e:
                answer = f"❌ Error: {str(e)}"
                sources = []

        st.markdown(answer)
        if sources:
            st.caption(f"📄 Sources: {', '.join(sources)}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })