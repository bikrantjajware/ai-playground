from dotenv import load_dotenv
load_dotenv()
import os
import requests
import re
import json
import time
import  subprocess
from openai import OpenAI


model = 'openrouter/free'
API_KEY = os.getenv('OPEN_ROUTER_API_KEY')

client = OpenAI( base_url="https://openrouter.ai/api/v1",api_key=API_KEY)




response = client.chat.completions.create(
    model=model,
    messages=[{ 'role': 'user', 'content': 'what is 2+2? '} ],
    temperature=0.0,
    max_tokens=50
)

print(f'response: {response.choices[0].message.content}')
print(f'in: {response.usage.prompt_tokens} , out: {response.usage.completion_tokens}')
print(f'model used: {response.model}')