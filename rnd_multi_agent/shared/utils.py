from dotenv import load_dotenv
load_dotenv()

from enum import Enum
from exa_py import Exa

exa = Exa()



class ToolStatus(str, Enum):
  NO_RESPONSE = 'no_response'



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


def search(query: str, max_results: int = 5) -> str:

  response = exa.search(
    query,
    num_results=max_results,
    type='auto',
    include_text=True,
    highlights=True,
    contents={"highlights": True},
  )
  return [ {
    'title': result.title,
    'url': result.url,
    'published_date': result.published_date,
    'snipper': result.text[:1000] if result.text else None,
    'highlights': result.highlights
  } for result in response.results ]
  


def fetch_webpage(url: str):
  '''
  fetch and extract contents of a webpage
  '''
  response = exa.get_contents(url=url, text=True)
  if not response.results:
    return {"error": "Unable to fetch webpage"}

  result = response.results[0]
  return {
    'title': result.title,
    'url': result.url,
    'content': result.text
  }
