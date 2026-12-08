from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.utilities import GoogleSerperAPIWrapper
from langgraph.checkpoint.memory import MemorySaver
import os

llm = ChatGroq(model="openai/gpt-oss-20b", api_key=os.getenv("Groq_API_Key"))
search = GoogleSerperAPIWrapper(api_key=os.getenv("SERPER_API_KEY"))

agent = create_agent(
    model=llm,
    tools=[search.run],
    system_prompt="You are a agent and can search any question on Google",
    checkpointer=MemorySaver()
)

while True:
    query = input("User: ")
    if query == ['exit', 'quit', 'bye']:
        print("Good Bye 👋")
        break

    response = agent.invoke(
        {"messages": [{"role": "user", "content": query}]},
        {"configurable": {"thread_id": "thread-1"}}
        )

    print("AI: ",response["messages"][-1].content)
