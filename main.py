from dotenv import load_dotenv
import os
from langchain_core.messages import HumanMessage,AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.agents import create_openai_tools_agent , AgentExecutor
from langchain_core.prompts import MessagesPlaceholder
from todoist_api_python.api import TodoistAPI

load_dotenv()

todoist_api_key = os.getenv("TODOIST_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")

todoist = TodoistAPI(todoist_api_key)



@tool
def add_task(task , desc = None):
    """Adds a task to the task list . Use this whon the user wants to add or creat a new task."""
    todoist.add_task(content=task,
                     description=desc)

@tool
def show_tasks():
    """Shows all the tasks in the task list."""
    results_paginator = todoist.get_tasks()
    tasks_list = []
    for tasks in results_paginator:
        for task in tasks:
            tasks_list.append(task.content)
    return (tasks_list)
        
    

tools = [add_task , show_tasks]

llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    google_api_key=gemini_api_key,
    temperature=0.3
)

system_prompt = """You are a helpful assistant. 
You will help the user add tasks.
you will help the user show tasks. in a bulleted format."""

prompt = ChatPromptTemplate([
    ("system", system_prompt),
    MessagesPlaceholder("History"),
    ("user", "{input}"), 
    MessagesPlaceholder("agent_scratchpad")
   
])

agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools , verbose=False)
#chain = prompt | llm | StrOutputParser()

#response = chain.invoke(input={"user_input": user_input})
history = []

while True:
    user_input = input("Enter your task request: ")
    response = agent_executor.invoke({"input": user_input , "History": history})
    print(response["output"])
    history.append(HumanMessage(content=user_input))
    history.append(AIMessage(content=response["output"]))
 


    