from openai import OpenAI
from dotenv import load_dotenv
import os
from web_scrapper import fetch_website_content

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

system_prompt = """You analyze the contents of the website and give a short and friendly 
summary . ignore navigation menus. respond in markdown"""

def summarize(web_address):
    website = fetch_website_content(web_address)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role":"system", "content": system_prompt},
            {"role":"user",   "content": f"Summarize this website:\n\n{website}"},
        ],
    )

    return response.choices[0].message.content