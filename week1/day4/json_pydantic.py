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

#Structuring the text and output
from pydantic import BaseModel
class Ticket(BaseModel):
    name: str
    email:str
    issue:str

schema=Ticket.model_json_schema()
response_format={
    "type":"json_object"
}
system_prompt=f"""Extract the personal information from the ticket strictly based on this schema and give a json output{schema}"""
msg_system={
    "role":"system",
    "content":system_prompt
}
text="Hello ji, Myself Chandru. My iphone is not at all working. My address is Karaikal. My mail id is chandramohanrs218@gmail.com. My phone number is 9876543210. "
prompt=f'''this is a customer ticket. Please extract the personal information from this {text}'''
    
#prompt="hey broo, rahul gandhi here, wassup with the delimitation bill broo?? keep it chill and informal."
# prompt="suggest some names for my condom company"

# msg_system={
#     "role":"system",
#     #"content":"You are Narendra modi"
#     "content":"You are a senior brand manager who have developed multiple unicorn brands"
# }

msg={
    "role":role,
    "content":prompt
}

msgs=[msg_system, msg]
response=client.chat.completions.create(model=model, messages=msgs,temperature=0,response_format=response_format)
ans=response.choices[0].message.content
print(ans)


# reading the json
import json
raw_json=ans
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)
print(ticket.email)
print(ticket.issue)