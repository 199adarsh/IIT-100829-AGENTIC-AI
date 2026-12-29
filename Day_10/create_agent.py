from datetime import datetime
import os
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.agents.middleware import wrap_tool_call
from dotenv import load_dotenv
from langchain_tavily import TavilySearch

load_dotenv()

@tool
def get_dateTime() -> str:
    """
    Returns the current local date and time.
    Use this tool when the user asks for today's date,
    the current time, or the current day of the week.
    """
    print("get_dateTime tool called ")
    return datetime.now().strftime("%A, %Y-%m-%d %H:%M:%S")

web_search = TavilySearch(max_results = 5 , topic = "general")

aiModel = init_chat_model(model = "groq:qwen/qwen3.8-27b", api_key =os.getenv("GROQ_API_KEY") ,temperature = 0.5 )

aiAgent = create_agent(
            aiModel, 
            tools=[get_dateTime,web_search],
            system_prompt="""
                You are a smart 'AI Agent' who uses appropriate tools smartly for answering questions for the users answers

                1. Use 'current_date_time' tool to find the current date and time.
                2. Use 'web_search' tool to search the internet.
                3. Summarize retrieved information.
                4. Include the source URLs in your answer, if available.
                5. Do not use your internal knowledge to answer the user question.
                6. If you can't find the answer, just say 'I dont know'.

                """)

while True:
    question = input("\nAsk Anything: ")
    if question == "exit":
        break
    result = aiAgent.invoke({
        "messages": {
            "role": "user",
            "content": question
        }
    })
    answer = result["messages"][-1].content
    print(f"Answer: {answer}")
