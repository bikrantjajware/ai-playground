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

from dotenv import load_dotenv
load_dotenv()
import os
from openai import OpenAI



#tools
from utils import search, ToolStatus

API_KEY = os.getenv('OPEN_ROUTER_API_KEY')
MODEL = 'openrouter/free'




def web_search(query):
    try:
        return search(query)
    except Exception as e:
        print(f'search = {query}, failed with err: {e}')
        return ToolStatus.NO_RESPONSE





def main():
    client = OpenAI(base_url='https://openrouter.ai/api/v1/', api_key=API_KEY)
    system_tools = [
        {
            'fn': web_search,
            'description': 'Use this tool to make web searches, ex:- whats capital of india?'
        }
    ]
    system_prompt = f'''
                you are a research agent, you accept a research task, and produce an output, as text or code.
                you have access to these tools
                {system_tools}
                use python for any coding tasks
                for tool call follow this format:
                
    '''






main()

