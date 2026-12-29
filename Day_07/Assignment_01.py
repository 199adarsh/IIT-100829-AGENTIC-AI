# Day 07 - Assignment 01: Student Assistant Agent
# Implements @tool functions, logging middleware, and message history inspection.

import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
from langchain.chat_models import init_chat_model
from langchain.tools import tool

load_dotenv()

# Sample in-memory student records
STUDENTS = {
    "101": {
        "name": "Aarav Sharma",
        "course": "PG-DAC",
        "marks": {"Python": 85, "SQL": 78, "GenAI": 92},
    },
    "102": {
        "name": "Priya Nair",
        "course": "PG-DMC",
        "marks": {"Python": 64, "SQL": 70, "GenAI": 68},
    },
    "103": {
        "name": "Rohan Verma",
        "course": "PG-DAC",
        "marks": {"Python": 32, "SQL": 45, "GenAI": 38},
    },
}


@tool
def search_student(roll_number: str) -> str:
    """Search student details (name and course) using their roll number."""
    student = STUDENTS.get(roll_number.strip())
    if not student:
        return f"No student found with Roll Number {roll_number}."
    return f"Roll No: {roll_number}, Name: {student['name']}, Course: {student['course']}"


@tool
def check_marks(roll_number: str) -> str:
    """Get subject-wise marks for a student using their roll number."""
    student = STUDENTS.get(roll_number.strip())
    if not student:
        return f"No student found with Roll Number {roll_number}."
    return f"Marks for {student['name']} (Roll {roll_number}): {student['marks']}"


@tool
def calculate_percentage(roll_number: str) -> str:
    """Calculate the overall percentage for a student using their roll number."""
    student = STUDENTS.get(roll_number.strip())
    if not student:
        return f"No student found with Roll Number {roll_number}."
    marks = student["marks"].values()
    percentage = sum(marks) / len(marks)
    return f"{student['name']} (Roll {roll_number}) Percentage: {percentage:.2f}%"


@tool
def check_result(roll_number: str) -> str:
    """Check whether a student passed or failed (requires >= 40 in every subject)."""
    student = STUDENTS.get(roll_number.strip())
    if not student:
        return f"No student found with Roll Number {roll_number}."
    marks = student["marks"]
    passed_all = all(score >= 40 for score in marks.values())
    percentage = sum(marks.values()) / len(marks)
    status = "PASS" if passed_all else "FAIL"
    return f"Result for {student['name']} (Roll {roll_number}): {status} ({percentage:.2f}%)"


@wrap_model_call
def logging_middleware(request, handler):
    """Logs before and after each LLM call during agent execution."""
    print(f"[Middleware] Before LLM call | Messages in request: {len(request.messages)}")
    response = handler(request)
    print("[Middleware] After LLM call  | Model responded")
    return response


def print_message_history(messages):
    """Inspect every message in the agent conversation to observe tool-calling flow."""
    print("\n--- Message History Inspection ---")
    for idx, msg in enumerate(messages, start=1):
        role = getattr(msg, "type", type(msg).__name__)
        tool_calls = getattr(msg, "tool_calls", None)
        if tool_calls:
            print(f"{idx}. [{role}] Tool Calls: {tool_calls}")
        else:
            print(f"{idx}. [{role}] {msg.content}")


def build_agent():
    """Create the Student Assistant Agent with all tools and logging middleware."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set in environment or .env file.")

    llm = init_chat_model("groq:openai/gpt-oss-20b", api_key=api_key, temperature=0.0)
    tools = [search_student, check_marks, calculate_percentage, check_result]
    return create_agent(
        model=llm,
        tools=tools,
        middleware=[logging_middleware],
        system_prompt="You are a helpful Student Assistant. Use tools to answer student queries accurately.",
    )


def main():
    try:
        agent = build_agent()
    except Exception as err:
        print("Agent setup error:", err)
        return

    sample_prompts = [
        "Find details and marks for roll number 101.",
        "Did roll number 103 pass or fail, and what is their percentage?",
    ]

    for prompt in sample_prompts:
        print(f"\n=== Prompt: {prompt} ===")
        result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
        print("Final Answer:", result["messages"][-1].content)
        print_message_history(result["messages"])

    while True:
        user_q = input("\nAsk Student Assistant (or 'exit'): ").strip()
        if user_q.lower() == "exit":
            break
        if not user_q:
            continue
        result = agent.invoke({"messages": [{"role": "user", "content": user_q}]})
        print("Answer:", result["messages"][-1].content)
        print_message_history(result["messages"])


if __name__ == "__main__":
    main()
