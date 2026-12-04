import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("api key not found.....errrorrrrr")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"
role="user"
#prompt="hey broo, rahul gandhi here, wassup with the delimitation bill broo?? keep it chill and informal."
prompt="suggest some names for my condom company"

msg_system={
    "role":"system",
    #"content":"You are Narendra modi"
    "content":"You are a senior brand manager who have developed multiple unicorn brands"
}

msg={
    "role":role,
    "content":prompt
}

msgs=[msg_system, msg]
response=client.chat.completions.create(model=model, messages=msgs,temperature=1)
#print(response)
print("**************************************")
ans=response.choices[0].message.content
print(ans)