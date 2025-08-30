from langchain_core.tools import Tool, tool
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

@tool
def estimate_task_time(task_description: str, complexity: str = "medium") -> str:
    """
    Estimate how long a task or project will take based on description and complexity level.
    Use this when user wants to know if they can fit a task into their available time.
    
    Args:
        task_description: Brief description of the task or project
        complexity: Task complexity level (options: "simple", "medium", "complex")
        
    Returns:
        Time estimate with breakdown and recommendations for scheduling
    """
    # Mock estimation logic (in real app, this might use ML or historical data)
    complexity_multipliers = {
        "simple": 1.0,
        "medium": 1.5, 
        "complex": 2.5
    }
    
    # Basic time estimates based on task keywords
    base_estimates = {
        "presentation": 120,  # 2 hours
        "report": 180,        # 3 hours  
        "meeting prep": 45,   # 45 minutes
        "review": 60,         # 1 hour
        "email": 30,          # 30 minutes
        "call": 60,           # 1 hour
        "analysis": 150,      # 2.5 hours
        "coding": 240,        # 4 hours
        "writing": 120,       # 2 hours
    }
    
    # Find matching keywords
    task_lower = task_description.lower()
    estimated_minutes = 90  # default
    
    for keyword, base_time in base_estimates.items():
        if keyword in task_lower:
            estimated_minutes = base_time
            break
    
    # Apply complexity multiplier
    multiplier = complexity_multipliers.get(complexity, 1.5)
    final_minutes = int(estimated_minutes * multiplier)
    
    # Format response
    response = f"⏱️ Task Estimation: {task_description}\n\n"
    response += f"📊 Analysis:\n"
    response += f"• Base estimate: {estimated_minutes//60}h {estimated_minutes%60}m\n"
    response += f"• Complexity: {complexity} (×{multiplier})\n"
    response += f"• **Final estimate: {final_minutes//60}h {final_minutes%60}m**\n\n"
    
    # Add scheduling recommendations
    if final_minutes <= 60:
        response += f"💡 Scheduling: Can fit in most free time slots"
    elif final_minutes <= 120:
        response += f"💡 Scheduling: Needs 2+ hour block of focused time"
    else:
        response += f"💡 Scheduling: Consider breaking into smaller chunks or dedicating half-day"
    
    return response

# Unit test using langchain
if __name__ == "__main__":
    test_tasks = [
        ("Prepare presentation for Monday meeting", "medium"),
        ("Write detailed project report", "complex"),
        ("Quick email responses", "simple"),
        ("Code new feature for app", "complex"),
        ("Review team submissions", "medium"),
        ("Set up client call", "simple")
    ]
    
    for desc, comp in test_tasks:
        # Call the function directly for testing
        result = estimate_task_time.func(task_description=desc, complexity=comp)
        print(f"Task: {desc} | Complexity: {comp}\n{result}\n")
    
    # Inspect tool metadata  
    print("\n=== Tool Metadata (What LLM Sees) ===")
    print(f"tool name: {estimate_task_time.name}")
    print(f"tool description: {estimate_task_time.description}")
    schema = estimate_task_time.args_schema.schema()
    import json
    print(f"tool args schema: {json.dumps(schema, indent=2)}")