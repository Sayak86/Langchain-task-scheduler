# Tool Structure
---

We can use the @tool decorator to convert a function to a tool. When we use @tool, it creates a wrapper object around your function, not just a simple function.

What Actually Happens

Lets say our tool function is 

@tool
def check_emails(param: str):
    """Check emails"""
    return "email result"

* This is NOT just a function anymore!
* It's a LangChain StructuredTool object that wraps your function

The tool object structure is that check_email will be converted to StructuredTool object

check_emails (StructuredTool object)

├── name (string) - the tool name

├── description (string) - from your docstring  

├── func (callable) - your original function

├── args_schema (BaseModel) - parameter schema

└── other LangChain metadata

To extract tool information the best idea is to define a helper method, this can check the object and extract data accordingly
def get_tool_info(tool):
    Info = {}
    If hasattr(tool, 'name'):
        info['name'] = tool.name
    elIf hasattr(tool, '__name__'):
        info['name'] = tool.__name__
        
    elIf hasattr(tool, 'func_'):
        info['name'] = tool.func.__name__
        
     else:
            info['name'] = 'Unknown'

---


![alt text](image.png)

# LLM
---

Langchain supports different llms as well as custom end points to access any standard LLM.
When we use

llm = ChatOpenAI(
    openai_api_key=OPENAI_API_API_KEY,
    model_name= "gpt-4o",
    temperature=0.1,
    max_retries=3,
)
 
response = llm.invoke("What is the capital of Mesopotamia?")

What happens in the backend
ChatOpenAI Object

├── HTTP Client (for API calls)

├── Authentication (API key handling)  

├── Model Configuration (temperature, max_tokens, etc.)

├── Message Formatting (converts to OpenAI's JSON format)

├── Response Processing (handles OpenAI's response format)

├── Error Handling (retries, rate limits)

├── Token Management (counting, limits)

└── Function Calling Support (tool integration)


1. Message formatting = converts the query string to OpenAI standard
2. HTTP post request to chat completion end point
3. Create the json payload
    {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": "What's the weather today?"}],
        "temperature": 0.1,
        "tools": [...] // if tools are bound
    }
4. Parses OpenAI response to Langchain format
5. Handles exception - retry, token count limit


# ChatPromptTemplate
---
Langchain offers various classes and methods to assist constructing and working with prompts, making it easier to manage complex tasks with language models.

Prompt templates provide a structured guide to the developers to create , manage and maintain prompts in a homogeneous fashion.

There are 2 many methods available for the core class ChatPromptTemplate 
   1. PromptTemplate.from_template - It accepts only string as input
    
    template = ChatPromptTemplate.from_template("""
    System: You are a helpful assistant.
    User: Give me short details on {description_type} of the geo political area {region_name}
    Assistant: I will certainly give you the details.
    """)
    
    This is useful for simple or single turn chat
    
    2. ChatPromptTemplate.from_messages -  It accepts s list where each element is a tuple. Each tuple has 2 attributes role and content
    
    chat_template = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful AI bot. Your name is {name}."),
            ("human", "Hello, how are you doing?"),
            ("ai", "I'm doing well, thanks!"),
            ("human", "{user_input}"),
        ]
    )
    
    So this is useful when we need to maintain a multiturn chat, each time user's message can be different. And We need to pass the AI response to the chat.
        ○ Building agents with tools
        ○ Multi-turn conversations
        ○ You want proper conversation structure
        ○ Working with modern LLMs
    
    Formatting prompt
    As in both cases above, we see the phenomena of referring dynamic variable. The injection can be performed using format_messages
    
    
    template = ChatPromptTemplate.from_messages([
        ("system", "You are helpful"),
        ("user", "{input}")
    ])
    
 
    messages = template.format_messages(input="Hello")
    print(messages)
    Output: [SystemMessage(content="You are helpful"), HumanMessage(content="Hello")]

    ======================================================================================================

    template = ChatPromptTemplate.from_template(
        "System: You are helpful\nUser: {input}"
    )
    
    messages = template.format_messages(input="Hello") 
    print(messages)
    [SystemMessage(content="System: You are helpful\nUser: Hello")]

    # Agent Workflow
    ---   
    ## create_tool_calling_agent
   
   It creates the agent, this is the perfect strategist that
    1. Reads user questions
    2. Can assess the tools it is having
    3. Can build the logical sequence of calling tools
    4. Parses the result
    5. Reason about the tool result
   
   It can not
    1. Calls the tools
    2. Handle error
    3. Manage conversational flow
    4. Execute the plan it creates
   
   
   This function create an intelligent decision making system using the available tools. It does following
    1. Reads user question
    2. Decides which tool/set of tools to call
    3. Call tools in the right order
    4. Combine results
   
   It needs 3 arguments - llm, tools , prompt_template . It returns A Runnable sequence representing an agent. It takes as input all the same input variables as the prompt passed in does. It returns as output either an AgentAction or AgentFinish.
   
   agent = create_tool_calling_agent(llm, tools, prompt)
   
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
   
                   When user asks about the time available to complete a task, use estimate_task_time , check_calendar and  check_emails too.
                   When users ask about priorities, consider checking emails for urgency.
            
               """
            ),
            ("user", "{input}"),
            ("placeholder", "{agent_scratchpad}")  # For intermediate steps
       ]
   )
   
   ### Create the agent
   agent = create_tool_calling_agent(
       llm = llm,
       tools= tools,
       prompt=agent_prompt  # must pass the ChatPromptTemplate object here, not string
   )
   
   ### create the agent executor
   agent_executor = AgentExecutor.from_agent_and_tools(agent=agent, tools=tools, verbose=True,max_iterations = 3)
   
   
   Finally Run the agent
   
   response = agent_executor.invoke({
               "tool_sets" : tool_description,
               "input": question
           })
   
   
   
   
  ## Agent Executor
   
   This is the action taker. If agent is the brain then it is the team that executes the strategy performed by agent.
   
   agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
   
   
   It performs the below steps
    1. Takes the agent's decision and carries them out
    2. Calls the tools
    3. Maintain the conversational flow 
    4. Controls how many steps the agent can take
    5. Handle errors when tool fails
   
   
    
   ## Starting the Conversation
   
   It triggers the complete workflow
   
   It is done by 
   agent_executor.invoke({})
   
    1. Gives the question to the agent
    2. Agent decides what to do
    3. Executor executes the plan
    4. Returns the final response
   
   
   
   ## Overall Work flow
   
   # Step 1: Create the brain
   agent = create_tool_calling_agent(llm, tools, prompt)
   
   # Step 2: Create the executor (brain + execution capability)
   agent_executor = AgentExecutor(agent=agent, tools=tools)
   
   # Step 3: Start working on a specific question
   response = agent_executor.invoke({"input": "Do I have time today?"})
   
   
   #### Behind the scene
   
    When you call:
   response = agent_executor.invoke({"input": "Check my emails"})
   
   ##### This happens internally:
   """
   1. AgentExecutor receives: "Check my emails"
   
   2. AgentExecutor asks Agent: "What should I do with this question?"
   
   3. Agent (the brain) thinks: "I need to call check_emails tool"
   
   4. Agent tells AgentExecutor: "Please call check_emails with timeframe='today'"
   
   5. AgentExecutor actually calls: check_emails("today")
   
   6. Tool returns: "📧 7 unread emails, 2 urgent"
   
   7. AgentExecutor gives result back to Agent: "Here's what the tool returned"
   
   8. Agent thinks: "Good, now I can respond to the user"
   
   9. Agent tells AgentExecutor: "Tell the user: 'You have 7 unread emails...'"
   
   10. AgentExecutor returns final response to you
   """
   
   
    
    
    
    












