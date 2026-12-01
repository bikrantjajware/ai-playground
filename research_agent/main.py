
'''
#assignments
1. context management - agent re-sends entire everything on each iteration, add a summarization step after every Nth turn, 
                        compare token usage before and after.
2. Planning step - modify to first create a plan (list of steps) then exec each one. 
                    Compare plan -> execute vs pure ReAct on the same task
3. multi agent - create a researcher (search, wiki tools), and coding agent (file crud, coding tools). 
                Build an orchestrator that routes tasks to right subagent.
4. web browsing - add fetch_webpage(url) tool, agent can now follow links, what new failure modes appear?
'''

from dotenv import load_dotenv
load_dotenv()
import os
import json
import time
from openai import OpenAI, BadRequestError

# from system_prompt import system_prompt_wo_planning as system_prompt
from system_prompt import system_prompt



API_KEY = os.getenv('OPEN_ROUTER_API_KEY')
# MODEL = 'openrouter/free'
MODEL = 'openai/gpt-oss-20b'


from tool_utils import execute_tool, system_tool_definitions
from utils import ToolStatus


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




'''
1 main agent, spawns 2 agents: researcher and developer
main agent creates
    > researcher will plan the steps to research input topic, visit multiple links on web find resources and insights. 
    > Generate a final report and return the path to main agent.
developer agent will receive path from main agent for generated report then create a concise file (pdf, doc,, py) as asked by main agent.

tools reqd
web_search
create_file
list files in a directory
compile/exec python file

'''
def main():
    user_query = 'write a short article, on how to clear Claude CCA-F certification and save the article as well formatted .md in ./resources/ path with file name claude_ccaf_guideline_<current_date>_<count>.md, where current date is date string, and count is int start with 0 and if file already exists for same date increase the last count'
    
    
    client = OpenAI(
        base_url='https://openrouter.ai/api/v1/', 
        api_key=API_KEY
        )
    
    
    messages = [
        {
            'role': 'system',
             'content': system_prompt,
        },
        {
            'role': 'user',
             'content': user_query,
        },
    ]
    MAX_ITER = 10
    final_response = ''
    previous_response_id = None

    for i in range(MAX_ITER):
        print(f'running itr: {i}')

        try:
            response = client.responses.create(
                    model=MODEL,
                    input=messages,
                    tools=system_tool_definitions,
                    reasoning={ 'summary': 'auto' }
                    # max_output_tokens=150
                    )
        except BadRequestError as e:
            # print(e.body)
            raise
       
        print(f'len resp: {len(response.output)}')
        messages.extend(response.output)
        tool_calls = []
        for item in response.output:
            if item.type == 'function_call':
                tool_calls.append(item)

            if item.type == 'reasoning':
                print(item.content[0].text)

        if response.status == 'completed' and len(tool_calls) == 0:
            print(f'Response is complete, final response: {response.output_text}')
            return response.output_text
        tool_op = []
        print(f'len tool calls: {len(tool_calls)}')
        for tool in tool_calls:
            print(f'tool: {tool.name}')
            args = json.loads(tool.arguments)
            tool_result = None
            start = time.perf_counter()
            try:
                tool_result = execute_tool(tool.name, args)
                status = 'success'
            except Exception as e:
                tool_result = { 'error': str(e) }
                status = 'failed'

            print({
                'tool_name': tool.name,
                'args': args,
                'status': status,
                'duration': round(time.perf_counter() - start,2),
                'result':  str(tool_result)[:300]
            })
            tool_op.append({
                'type': 'function_call_output',
                'call_id': tool.call_id,
                'output': json.dumps(tool_result)
            })

        print(f'tool calls op len: {len(tool_op)}')

        messages.extend(tool_op)
    print('completed loop')
    print(final_response)
    return final_response
    # print(response.output_text)
    
    






main()