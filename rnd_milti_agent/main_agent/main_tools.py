from enum import Enum


def invoke_tool(tool_name, kwargs):
    pass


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
