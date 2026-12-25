import streamlit as st
from data_handler import DataHandler
from utils import build_prompt,get_ollama_response


st.set_page_config(page_title="ScrapeRAG")
st.title("ScrapeRAG")

#cache the db so it loads only one per session
@st.cache_resource
def load_db():
    return DataHandler()

handler=load_db()
handler.check_database()

def show_docs(docs):
    with st.expander("Retrieved quotes"):
        for doc in docs:
            st.text(doc)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "docs" in msg:
            show_docs(msg["docs"])
# Handle new user input
if prompt := st.chat_input("Ask a question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching..."):
            docs, metas = handler.retrieve(prompt)
            final_prompt = build_prompt(prompt, docs)
            
            print("USER QUESTION:", prompt)
            print("RETRIEVED DOCUMENTS:", docs)
            print("FINAL PROMPT:", final_prompt)


            response = get_ollama_response(final_prompt, metas)
            st.markdown(response)
            show_docs(docs)
    st.session_state.messages.append({"role": "assistant", "content": response,"docs":docs})


