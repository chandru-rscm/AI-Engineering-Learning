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
prompt="who is narendra modi?"
msg={
    "role":role,
    "content":prompt
}
msgs=[msg]
response=client.chat.completions.create(model=model, messages=msgs)
print(response)
print("**************************************")
ans=response.choices[0].message.content
print(ans)