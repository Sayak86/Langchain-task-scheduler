import os
import sys,json
from langchain_openai import ChatOpenAI
from langchain.agents import create_tool_calling_agent,AgentExecutor
from langchain.prompts import ChatPromptTemplate
 

# Add the project root directory to Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
sys.path.insert(0, project_root)

from src.config.config import config
# import tools
from src.tools.estimate_task  import estimate_task_time
from src.tools.calendar_checker import check_calendar
from src.tools.email_checker import check_emails
from src.tools.task_priority  import prioritize_tasks 

settings = config()
OPENAI_API_API_KEY = settings['OPENAI_API_KEY']

# Initialize LLM
llm = ChatOpenAI(

    model_name= "gpt-4o",
    temperature=0.1,
    max_retries=3,
    api_key=OPENAI_API_API_KEY 
)
# tools setup
tool_settings = {
    "estimate_task_time": "estimate the time required for a task",
    "check_calendar": "check for the free slots in calendar",
    "check_emails": "check for urgent emails , status, count",
    "prioritize_tasks": "determine the priority of a task based on deadlines and importance"
}
def format_tools_dict(tools_dict):
    return "\n".join(f"- {key}: {value}" for key, value in tools_dict.items())

tool_description = format_tools_dict(tool_settings)

# Create the tools list
tools1 = [k for k in tool_settings.keys()]
print(tools1)
tools = [estimate_task_time, check_calendar, check_emails, prioritize_tasks]




# Build a prompt using ChatPromptTemplate
agent_prompt = ChatPromptTemplate.from_messages(
    [  
        (
            "system", 
            """
                You are an AI assistant that helps users manage their tasks and schedule effectively.
                You have access to the following tools:
                {tool_sets}

                When given a user input, decide if you need to use one of the tools to assist the user.
                Guidelines:
                - Always be helpful and concise
                - Use tools when you need information to answer questions
                - Combine information from multiple tools when helpful
                - Give practical, actionable advice
                - If you don't know the answer, just say you don't know. Don't make up an answer.

                When user asks about the time availble to complete a task, use estimate_task_time , check_calendar and  check_emails too.
                When users ask about priorities, consider checking emails for urgency.
         
            """
         ),
         ("user", "{input}"),
         ("placeholder", "{agent_scratchpad}")  # For intermediate steps
    ]
)
messages = agent_prompt.format_messages(
    tool_sets=tool_description,
    input = "What can you help me with?"
)

# Create the agent
agent = create_tool_calling_agent(
    llm = llm,
    tools= tools,
    prompt=agent_prompt
)

# create the agent executor
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True,max_iterations=3)

if __name__ == "__main__":
    test_questions = [
        """
        I have a board presentation next week that's super important. I also have 3 other projects due this month.
        My calendar looks packed, and I haven't checked emails in 2 days.
        I'm feeling overwhelmed - help me figure out what to prioritize and when I can work on what.

        """
    ]
    for question in test_questions:
        print(f"\n\nQuestion: {question}")
        response = agent_executor.invoke({
            "tool_sets" : tool_description,
            "input": question
        })
        print(f"Response: {response['output']}")

        print("-----"*22)

