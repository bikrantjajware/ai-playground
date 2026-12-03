from dotenv import load_dotenv
load_dotenv()

from enum import Enum
from exa_py import Exa

class ToolStatus(str, Enum):
  NO_RESPONSE = 'no_response'


def search(query: str) -> str:
  exa = Exa()
  result = exa.search(
    query,
    type='auto',
    contents={"highlights": True},
  )
  if result.results:
     i = 0
     title = result.results[i].title 
     highlights = result.results[i].highlights 
     return f'{title} \n {highlights}'
  return ToolStatus.NO_RESPONSE



def add_user_message(messages, prompt):
    messages.append({
        'role': 'user',
        'content': prompt
    })

def add_assistant_message(messages, prompt):
    messages.append({
        'role': 'assistant',
        'content': prompt
    })
