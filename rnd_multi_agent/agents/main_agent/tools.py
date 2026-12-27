from agents.research_agent.agent import research_agent
from agents.developer_agent.agent import developer_agent


main_tool_definitions = [
    {
        'type': 'function',
        'name': 'invoke_researcher',
        'description': 'Invoke an researcher agent to complete research and produce artifact',
        'parameters':{
            'type': 'object',
            'properties':{
                'prompt':{
                    'type': 'string',
                    'description': 'A concise prompt to guide agent to complete the given task'
                },
                'output_path':{
                    'type': 'string',
                    'description': 'path where the agent will save the generated artifact'
                }
            },
            'required': ['prompt', 'output_path'],
            'additionalProperties': False,
            'strict': True
        }
    },
    {
        'type': 'function',
        'name': 'invoke_developer',
        'description': 'Invoke a developer agent to develop the required final artifact',
        'parameters':{
            'type': 'object',
            'properties': {
                'prompt':{
                    'type': 'string',
                    'description': 'A concise prompt to guide agent to complete the given task'
                },
                'input_path':{
                    'type': 'string',
                    'description': 'Path of the artifact produced by researcher agent and to be '
                    ' used by developer agent to create the final artifact'
                },
                'output_path':{
                    'type': 'string',
                    'description': 'path where the agent will save the generated artifact'
                }
            },
            'required': ['input_path','prompt', 'output_path'],
            'additionalProperties': False,
            'strict': True
        }
    }
]



def invoke_researcher(prompt: str, output_path:str):
    try:
        return research_agent(prompt, output_path)
    except Exception as e:
        return { 'error': e }

def invoke_developer(prompt: str, input_path: str, output_path: str):
    try:
        return developer_agent(prompt, input_path, output_path)
    except Exception as e:
        return { 'error': e }



tool_map = {
    'invoke_researcher': invoke_researcher,
    'invoke_developer': developer_agent,
}

def execute_tool(tool_name, tool_args):
    tool = tool_map[tool_name]
    if not tool:
        raise Exception('tool not found')

    return tool(**tool_args)