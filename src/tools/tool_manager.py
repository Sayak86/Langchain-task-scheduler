from estimate_task import estimate_task_time
from calendar_checker import check_calendar
from email_checker import check_emails
from task_priority  import prioritize_tasks  # Add this import

import json

def get_tool_name(tool):
    info ={}
    """Helper function to get tool name regardless of decoration"""

    if hasattr(tool, '__name__'):
        info['name']=f"####__name__###{tool.__name__}"

    elif hasattr(tool, 'func') and hasattr(tool.func, '__name__'):
        info['name']=f"###func###{tool.func.__name__}"

    elif hasattr(tool, 'name'):
        info['name']=f"###name###{tool.name}"

    if hasattr(tool, 'description'):
        info['description']=tool.description

    if hasattr(tool, 'args_schema'):
        schema = tool.args_schema.schema()
        info['args_schema']=schema
        
    return info
# Show all tool metadata
print("=== Tool Metadata ===")
tools = [check_emails,check_calendar,estimate_task_time,prioritize_tasks]

for tool in tools:
    mytool = get_tool_name(tool)
    print(f"Tool name: {mytool.get('name','Unknown')}")
    print(f"Description: {mytool.get('description','No description available')}")
    schema = mytool.get('args_schema',{})  
    print(f"Args schema: {json.dumps(schema, indent=2)}")
    print("-----"*22)



