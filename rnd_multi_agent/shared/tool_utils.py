import subprocess
from shared.utils import ToolStatus
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from shared.utils import fetch_webpage, search


system_tool_definitions = [
    {
        'type': 'function',
        'name': 'web_search',
        'description': 'search the web for information',
        'parameters': {
            'type': 'object',
            'properties': {
                'query': {
                    'type': 'string',
                    'description': 'web search query'
                }
            },
            'required': ['query'],
            'additionalProperties': False
        },
        'strict': True,
        'eligible_agents': ['researcher']
    },
    {
        'type': 'function',
        'name': 'fetch_webpage',
        'description': 'fetch webpage as html given a page url',
        'parameters': {
            'type': 'object',
            'properties':{
                'url': {
                    'type': 'string'
                }
            },
            'required': ['url'],
            'additionalProperties': False
        },
        'strict': True,
        'eligible_agents': ['researcher']
    },
    {
        "type": "function",
        "name": "create_file",
        "description": "Create or update a file with the provided content.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string"},
                "content": {"type": "string", 'description': 'complete file content'}
            },
            "required": ["file_path", "content"],
            "additionalProperties": False
        },
        "strict": True,
        'eligible_agents': ['researcher', 'developer']
    },
    {
        "type": "function",
        "name": "read_file",
        "description": "Read a file content",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string"}
            },
            "required": ["file_path"],
            "additionalProperties": False
        },
        "strict": True,
        'eligible_agents': ['researcher', 'developer']
    },
    {
        'type': 'function',
        'name': 'list_directory',
        'description': 'list all files and folders of a directory',
        'parameters':{
            'type': 'object',
            'properties':{
                'path': {
                    'type': 'string',
                    'description': 'path of the directory to list'
                    }
            },
            'additionalProperties': False,
            'required': ['path']
        },
        'strict': True,
        'eligible_agents': ['researcher', 'developer']
    },
    {
        'type': 'function',
        'name': 'get_current_date',
        'description': 'get current date, local timezone (Asia/Kolkata) in ISO format',
        'parameters':{
            'type': 'object',
            'properties': {},
            'additionalProperties': False
        },
        'strict': True,
        'eligible_agents': ['researcher', 'developer']
    }
]






def web_search(query):
    try:
        return search(query)
    except Exception as e:
        print(f'search = {query}, failed with err: {e}')
        return ToolStatus.NO_RESPONSE



def create_file(file_path, content):
    try:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return str(path.resolve())
    except OSError as e:
        raise RuntimeError(f"Failed to create/update file: {e}") from e


def list_directory(path):
    result = subprocess.run(['ls', path],capture_output=True, text=True)
    try:
        return [ str(file.resolve()) for file in Path(path).iterdir()]
    except OSError as e:
        raise Exception(f'failed to list directory at {path}, err: {e}')

def read_file(file_path):
    try:
        return Path(file_path).read_text(encoding='utf-8')
    except OSError as e:
        raise Exception(f'failed to read file at {file_path} with err: {e}')


def get_current_date():
    return datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()


tools_dict = {
    'web_search': web_search,
    'create_file': create_file,
    'list_directory': list_directory,
    'read_file': read_file,
    'get_current_date': get_current_date,
    'fetch_webpage': fetch_webpage
}


def execute_tool(tool_name, args):
    tool = tools_dict.get(tool_name)
    if not tool:
        raise Exception('tool not found')
    return tool(**args)

