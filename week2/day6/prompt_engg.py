import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables")

client = Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"

def llm_ans(prompt):
    msg={
        "role": "user",
        "content": prompt
    }
    msgs=[msg]
    response=client.chat.completions.create(model=model,messages=msgs)
    ans=response.choices[0].message.content
    return ans

bad_prompt=f"""
#role
You are a support assistant in a mobile/laptop company.
#task
you have to classify the issue in category
#constraint
you have to classify the issue in one of the three categories namely billing, techical, return
#output_format
Your answer should be in one word only and the one word should be the one of them given in the constraint
#example
for instance if a user complaint says he wants a refund, it should classify it as return
#fallback
if the issue is unrelated to any of the cateforeis mentioned in the constaint, then the answer should be other
this is a user complaint: 
my laptop driver is not working.
"""
print(llm_ans(bad_prompt))