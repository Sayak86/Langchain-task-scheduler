from langchain.tools import tool
import json
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning) 

@tool
def prioritize_tasks(task_name :str, deadline: str = "today") -> str:
    """
        This tool prrioratizes tasks based on urgency and importance.
        If a task is due soon or is critical, it should be prioritized higher.
        And accordingly medium and low priority tasks are assigned.

        Args:
            task_name: Name or description of the task
            deadline: Deadline for the task (e.g., "today", "tomorrow", "next week")
        Returns:
            str: Priority level of the task (High, Medium, Low).

    """
    # Logic to determine priority
    # Check for keyworfds indicating urgency or importance in the 
    # task name
    high_priority_tasks = ["review", "report", "presentation" ,"fix bug", "deploy"]
    medium_priority_tasks = ["email", "call", "meeting prep", "implementation"]
    low_priority_tasks = ["reading", "research", "documentation"]

    # deadline impact
    deadline_impact = {
        "today": 2,
        "tomorrow": 1,
        "next week": .5
    }
    priority_score = 0
    task_lower = task_name.lower()
    for keyword in high_priority_tasks:
        if keyword in task_lower:
            priority_score += 3
            break   
    for keyword in medium_priority_tasks:
        if keyword in task_lower:
            priority_score += 2
            break
    for keyword in low_priority_tasks:
        if keyword in task_lower:
            priority_score += 1
            break
    priority_score *= deadline_impact.get(deadline, 1)  
    if priority_score >= 4:
        return "🔴 High Priority"
    elif priority_score >= 2:
        return "🟠 Medium Priority"
    else:
        return "🟢 Low Priority" \
                + "\n\n💡 Note: This is a general guideline. Adjust based on your specific context and workload."
# Test the tool
if __name__ == "__main__":
    test_tasks = [
        ("Finish the report for the meeting", "today"),
        ("Prepare slides for presentation", "tomorrow"),
        ("Read articles on new technology trends", "next week"),
        ("Fix critical bug in production", "today"),
        ("Schedule team meeting", "tomorrow"),
        ("Update project documentation", "next week")
    ]
    
    print("=== Tool details === ")
    print(f"Tool name: {prioritize_tasks.name}")
    print(f"Description: {prioritize_tasks.description}")
    print(f"Args schema: {json.dumps(prioritize_tasks.args_schema.model_json_schema(), indent=2)}")
    print("-----"*22)

    for desc, dl in test_tasks:
        result = prioritize_tasks.func(task_name=desc, deadline=dl)
        print(f"Task: {desc} | Deadline: {dl}\nPriority: {result}\n")

