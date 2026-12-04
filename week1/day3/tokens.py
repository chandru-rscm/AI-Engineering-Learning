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

prompt1="hi"
prompt2="explain time travel under 100 words"
prompt3="write a 1000 words essay on LightGBM"

prompts=[prompt1, prompt2, prompt3]
for prompt in prompts:
    msg={
    "role":role,
    "content":prompt
    }
    msgs=[msg]
    response=client.chat.completions.create(model=model,messages=msgs,max_tokens=1000)
    usage=response.usage
    print(f"Prompt: {prompt}--> my token: {usage.prompt_tokens}  completion tokens: {usage.completion_tokens}  total tokens:{usage.total_tokens} finish reason:{response.choices[0].finish_reason}")
    
#prompt="hey broo, rahul gandhi here, wassup with the delimitation bill broo?? keep it chill and informal."
# prompt="suggest some names for my condom company"

# msg_system={
#     "role":"system",
#     #"content":"You are Narendra modi"
#     "content":"You are a senior brand manager who have developed multiple unicorn brands"
# }

# msg={
#     "role":role,
#     "content":prompt
# }

# msgs=[msg_system, msg]
# response=client.chat.completions.create(model=model, messages=msgs,temperature=1)
# #print(response)
# print("**************************************")
# ans=response.choices[0].message.content
# print(ans)