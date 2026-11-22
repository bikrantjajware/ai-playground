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

'''
#assignments
1. context management - agent re-sends entire everything on each iteration, add a summarization step after every Nth turn, 
                        compare token usage before and after.
2. Planning step - modify to first create a plan (list of steps) then exec each one. 
                    Compare plan -> execute vs pure ReAct on the same task
3. multi agent - create a researcher (search, wiki tools), and coding agent (file crud, coding tools). 
                Build an orchestrator that routes tasks to right subagent.
4. web browing - add fetch_webpage(url) tool, agent can now follow links, what new failure modes appear?


'''