# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from dot_env import load_dotenv
# from web_scrapper import fetch_website_content

# prompt = ChatPromtTemplate.from_template(
#     "give a short, freindly summary of this website:\n\n{website}"
# )

# model = ChatOpenAI(model = "llama-3.3-70b-versatile", temperature=0.3)

# parser = StrOutputParser()

# chain = prompt | model | parser

# def summarize(url):
#     return chain.invoke({website: fetch_website_content(url)})

# print(summarize("https://anthropic.com"))

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os
from web_scrapper import fetch_website_content  # reuse Class 1's scraper
load_dotenv()

prompt = ChatPromptTemplate.from_template(            # ①
    "Give a short, friendly summary of this website:\n\n{website}")

# model  = ChatOpenAI(model="llama-3.3-70b-versatile", temperature=0.3)   # ②

model = ChatOpenAI(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0.3
)

parser = StrOutputParser()                             # ③

chain = prompt | model | parser                        # ④

def summarize(url):
    return chain.invoke({"website": fetch_website_content(url)})   # ⑤

# print(summarize("https://anthropic.com"))