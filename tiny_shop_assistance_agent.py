from openai import OpenAI
from dotenv import load_dotenv
import json
import os
import gradio as gr
   

load_dotenv()

prices = {"shoe": 899, "pants": 900, "cap": 200, "shorts": 400, "bag": 700}

def get_price(item):
    print(f"tool called: get_price({item})")
    return f"{prices.get(item.lower(), 'unknown')}"

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# tiny agent code

def agent(user_message):
    messages = [{"role": "user", "content": user_message}]

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        tools=tools
    )

    msg = response.choices[0].message

    if msg.tool_calls:
        messages.append(msg)
        for call in msg.tool_calls:
            print(call.function.arguments)
            args = json.loads(call.function.arguments)
            result=get_price(args["item"])
            messages.append({"role":"tool", "tool_call_id": call.id, "name": "get_price", "content":result})
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        msg = response.choices[0].message

    return msg.content


tools = [{
    "type":"function",
    "function": {
        "name": "get_price",
        "description": "get the price of the shop items , user asks about",
        "parameters": {
            "type": "object",
            "properties": {"item": {"type": "string", "description": "the item name"}},
            "required": ["item"],
        },
    },
}]

# print(agent("how much are the shoe"))
# print(agent("hi, how can you help with"))

          # the function you just wrote

def chat(message, history):          # ① Gradio fills these two in for you
    return agent(message)

gr.ChatInterface(fn=chat, title="🛍️ Smart Shop Assistant").launch(share=True)  # ②