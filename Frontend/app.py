import streamlit as st
import requests

st.set_page_config(
    page_title="Personal Finance AI",
    page_icon="💰",
    layout="centered",
    initial_sidebar_state="expanded"
)

if "chats" not in st.session_state:
    st.session_state.chats=[]
    st.session_state.active_chat=None
API_URL="https://videos-jennifer-uri-automated.trycloudflare.com/ask"

if not st.session_state.chats:
    st.session_state.chats.append({
        "title":"New Chat",
        "messages":[]
    })

    st.session_state.active_chat=0
def get_ai_response(question):

    response=requests.post(
        API_URL,
        json={"question":question},
        timeout=60
    )

    response.raise_for_status()

    data=response.json()

    answer=data["answer"]
    sources=data["sources"]

    return answer,sources

chat=st.session_state.chats[st.session_state.active_chat]
st.title("Personal Finance RAG")

for message in chat["messages"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

        if message["role"]=="assistant" and message.get("sources"):
            with st.expander("📄 Sources"):
                st.write(message["sources"])

st.markdown("""

<style>
/*Center the chat input*/

.stChatInput{
max-width:700px;
margin-left:auto;
margin-right:auto
}
</style>
""",unsafe_allow_html=True)
question=st.chat_input("Ask me anything....")


if question:


    chat["messages"].append({
        "role":"user",
        "content":question
    })

    if chat["title"]=="New Chat":
        chat["title"]=question[:30]


    answer,sources=get_ai_response(question)

    chat["messages"].append({
        "role":"assistant",
        "content":answer,
        "sources":sources
    })

    st.rerun()



st.sidebar.title("Personal Finance AI")

if st.sidebar.button("➕ New Chat"):
    st.session_state.chats.append({
        "title":"New Chat",
        "messages":[]
    })

    st.session_state.active_chat=len(st.session_state.chats)-1
    st.rerun()
st.sidebar.write("Chat History")

for i,chat_item in enumerate(st.session_state.chats):
    if st.sidebar.button(chat_item["title"],key=i):
        st.session_state.active_chat=i
        st.rerun()