# from langchain_core.prompts import ChatPromptTemplate, MessagePlaceholder
# from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

# prompt = ChatPromptTemplate.from_messages([
#     {"system", "you are a freindly tutor"},
#     MessagesPlaceholder("history"),
#     ("human", "{question}")
# ])

load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    ("system", "you are a friendly tutor"),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])

history = [
    HumanMessage(content="my name is shoeb"),
    AIMessage(content="hi shoeb")
]

model = ChatOpenAI(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0.3
)

chain = prompt | model

# history = [
#     HumanMessage(content="my name is shoeb"),
#     AIMessage(content="hi shoeb")
# ]

print(chain.invoke({"history": history, "question": "what is my name"}).content)