from dotenv import load_dotenv
load_dotenv()
import os
import json
import time
from openai import OpenAI, BadRequestError

from .system_prompt import system_prompt
from .tools import execute_tool, main_tool_definitions


API_KEY = os.getenv('OPEN_ROUTER_API_KEY')
# MODEL = 'openrouter/free'
REASONING_MODEL = 'nvidia/nemotron-3-ultra-550b-a55b:free'
SPEED_MODEL = 'nvidia/nemotron-3.5-lightning:free'



client = OpenAI(
    base_url='https://openrouter.ai/api/v1/', 
    api_key=API_KEY
    )


def main_agent(query):

    messages = [
        {
            'role': 'system',
             'content': system_prompt,
        },
        {
            'role': 'user',
             'content': query,
        },
    ]
    MAX_ITER = 20
    final_response = ''
    for i in range(MAX_ITER):
        print(f'running itr: {i}')

        try:
            response = client.responses.create(
                    model=SPEED_MODEL,
                    input=messages,
                    tools=main_tool_definitions,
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
            status = None
            try:
                tool_result = execute_tool(tool.name, args)
                status = 'success'
            except Exception as e:
                tool_result = { 'status': False, 'error': str(e) }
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
    
    


