from dotenv import load_dotenv
import os
load_dotenv()

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
import streamlit as st

llm = ChatGroq(model="openai/gpt-oss-20b", api_key=os.getenv("Groq_API_Key"), streaming=True)
search = GoogleSerperAPIWrapper()
tools = [search.run]

if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver()
    st.session_state.history = []


agent = create_agent(
    model=llm,
    tools=tools,
    checkpointer=st.session_state.memory,
    system_prompt="You are amazing ai agent and can search on google as well"
)

### Building web Chat UI
st.subheader("💬 QuickAnswer - Answers at the speed of thoughts")
for message in st.session_state.history:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)


query = st.chat_input("Ask anything!")
if query:
    st.session_state.history.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)

    response = agent.invoke(
    {"messages": [{"role": "user", "content": query}]},
    {"configurable": {"thread_id": "thread-1"}},
    stream_mode="messages"
    )

    ai_container = st.chat_message("ai")
    with ai_container:
        space = st.empty()

        message = ""

        for chunk in response:
            message = message + chunk[0].content
            space.write(message)

        st.session_state.history.append({"role": "ai", "content": message}) 


 