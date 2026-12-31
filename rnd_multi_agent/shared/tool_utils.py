import subprocess
import sys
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
    },
    {
        'type': 'function',
        'name': 'edit_file',
        'description': 'Use to replace old string with new string in a file, given file path',
        'parameters':{
            'type': 'object',
            'properties': {
                'file_path': { 'type': 'string', 'description': 'path of the file to be edited' },
                'old_string': { 'type': 'string', 'description': 'old string to be replaced in file' },
                'new_string': { 'type': 'string', 'description': 'new string to be replace the old string in the file' },
            },
            'additionalProperties': False,
            'required': ['file_path', 'new_string', 'old_string']
        },
        'strict': True,
        'eligible_agents': ['researcher', 'developer']
    },
    {
        'type': 'function',
        'name': 'compile_python_file',
        'description': 'Use to compile a python file, to check syntax errors and edit file',
        'parameters':{
            'type': 'object',
            'properties':{
                'file_path': { 'type': 'string', 'description': 'path of file to be compiled' },
            },
            'required': ['file_path'],
            'additionalProperties': False,
        },
        'strict': True,
        'eligible_agents': ['developer']
    },
    {
        'type': 'function',
        'name': 'execute_python_file',
        'description': 'Use to execute a python file, to check runtime errors and fix file',
        'parameters':{
            'type': 'object',
            'properties':{
                'file_path': { 'type': 'string', 'description': 'path of file to be executed' },
            },
            'required': ['file_path'],
            'additionalProperties': False,
        },
        'strict': True,
        'eligible_agents': ['developer']
    }
]


def edit_file(file_path: str, old_string: str, new_string: str):
    path = Path(file_path)
    if not path.is_file():
        return {"success": False, "error": "File not found"}

    content = path.read_text(encoding="utf-8")
    if old_string not in content:
        return {"success": False, "error": "Target text not found"}

    content = path.read_text(encoding="utf-8")
    if content.count(old_string) > 1:
        return {"success": False, "error": "Target text occurs multiple times" }
    
    updated_content = content.replace(old_string, new_string, 1)
    path.write_text(updated_content, encoding="utf-8")

    return {"success": True, "file_path": str(path)}


def compile_python_file(file_path:str):
    path = Path(file_path)
    
    if not path.is_file():
        return {"success": False, "error": "File not found"}

    try:
        source = path.read_text(encoding="utf-8")
        compile(source, str(path), "exec")
        return { 'success': True, 'message': 'Syntax is valid' }
    except SyntaxError as e:
        return {
            'success': False,
            'error': str(e),
            'line': e.lineno
        }

def execute_python_file(file_path:str):
    path = Path(file_path)
    
    if not path.is_file():
        return {"success": False, "error": "File not found"}

    try:
        result = subprocess.run(
            [sys.executable, str(path)],
            capture_output=True,
            text=True,
            timeout=10
            )
        return {
            'success': result.returncode == 0,
            'stdout': result.stdout,
            'stderr': result.stderr,
            'return_code': result.returncode
        }
    except subprocess.TimeoutExpired:
        return { 'success': False, 'stdout': 'Execution timed out' }
    
    except Exception as e:
        return { 'success': False, 'stdout': str(e) }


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
    'fetch_webpage': fetch_webpage,
    'execute_python_file': execute_python_file,
    'compile_python_file': compile_python_file,
    'edit_file': edit_file
}


def execute_tool(tool_name, args):
    tool = tools_dict.get(tool_name)
    if not tool:
        raise Exception('tool not found')
    return tool(**args)

