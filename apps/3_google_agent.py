from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_community.utilities import GoogleSerperAPIWrapper
import os

llm = ChatGroq(model="openai/gpt-oss-20b", api_key=os.getenv("Groq_API_Key"))
search = GoogleSerperAPIWrapper(api_key=os.getenv("SERPER_API_KEY"))

agent = create_agent(
    model=llm,
    tools=[search.run],
    system_prompt="You are a agent and can search any question on Google"
)

# quesiton = "can you check this url https://mrizwan-portfolio-dev.vercel.app/ and give me details"

# response = agent.invoke({"messages": [{"role": "user", "content": quesiton}]})

# print(response["messages"][-1].content)

while True:
    query = input("User: ")
    if query == ['exit', 'quit', 'bye']:
        print("Good Bye 👋")
        break

    response = agent.invoke({"messages": [{"role": "user", "content": query}]})

    print("AI: ",response["messages"][-1].content)
