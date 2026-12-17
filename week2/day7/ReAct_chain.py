import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
from time import sleep
import re

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("api key not found....errorr")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"

#tools
def get_product_price(product):
    if product=="iPhone 17":
        return 1000
    elif product=="iPhone 15":
        return 500
    else:
        return 0
    
def calc(expression):
    try:
        return eval(expression)
    except:
        return "calc error!!!"
    
tools={
    "get_product_price":get_product_price,
    "calc": calc
}

sys_prompt=f"""
You are a shopping assistant.
you have these tools:
get_product_price(product), calc(expression)
IMPORTANT:
you have to call exactly like these examples:
Action: get_product_price("iPhone 17")
Action: calc("2+4676")

Never write: 
get_product_price(product="iPhone 17")

Never write:
calc(expression="2+4676")

Follow these rules:
1. Decide what you need to do next.
2. Call only one tool at a time.
3. After writing an action, STOP immediately.
4. Never guess or invent a tool result.
5. Wait until you receive an Observation.
6. Then decide your next decision.
7. When task is complete, give the Final answer.

Format:
thought: what you need to do
action: tool_name(arguement)

When finished:
Final answer: your answer

"""

def run_agent(question):
    msgs=[
        {
            "role":"system",
            "content": sys_prompt
        },
        {
            "role":"user",
            "content": question
        }
        
    ]
    for step in range(5):
        print("\n-------------------")
        print("Step",step+1)
        print("---------------------")
        
        response=client.chat.completions.create(model=model,messages=msgs,temperature=0)
        ans=response.choices[0].message.content
        
        print(ans)
        
        if "Final answer:" in ans:
            break
        
        match=re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            ans
        ) 
        
        match = re.search(r"Action:\s*(\w+)\((.*)\)", ans, re.IGNORECASE)

        if match:
            tool_name = match.group(1)
            tool_input = match.group(2).strip().strip('"').strip("'")

            if tool_name in tools:
                observation = tools[tool_name](tool_input)
            else:
                observation = "Tool not found"
        else:
            observation = "No valid Action found. Use: Action: tool_name(argument)"
        print("Observation:", observation)
        
        msgs.append({
            "role": "assistant",
            "content": ans
        })
        
        msgs.append({
            "role": "user",
            "content": "Observation: " + str(observation)
            
        })
        sleep(5)

prompt="""
I have 5000 rupees. What is the price of iPhone 17? and how much money will i have left?
"""

run_agent(prompt)