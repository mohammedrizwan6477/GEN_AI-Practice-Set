from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv(override=True)

groq_api_key = os.getenv("Groq_API_Key")

# print("Groq API Key Found:", bool(groq_api_key))

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    groq_api_key=groq_api_key
)

prompts = [
    {"role": "user", "content": "Hello! My name is Rizwan?"},
    {"role": "ai", "content": "Hello, Rizwan! How can I help you today?"},
    {"role": "user", "content": "What is my name?"}
]
# res = llm.invoke(prompts)

# print(res.text)


#### Manage History ####

history = []
while True:
    query = input("User: ")
    if query.lower() in ["exit", "quit", "bye"]:
        print("Good Bye 👋")
        break

    history.append({"role": "user", "content": query})
    print("User", query)

    res = llm.invoke(history)
    history.append({"role": "ai", "content": res.text})

    print("AI:", res.text, "\n")

print("==>",history)