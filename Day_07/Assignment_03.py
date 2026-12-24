# Day 07 - Assignment 03: Library Assistant Agent
# Implements @tool functions, logging middleware, and message history inspection.

import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
from langchain.chat_models import init_chat_model
from langchain.tools import tool

load_dotenv()

# Sample in-memory library catalog
BOOKS = {
    "Clean Code": {"author": "Robert C. Martin", "available": 3, "issued_to": []},
    "Python Crash Course": {"author": "Eric Matthes", "available": 2, "issued_to": []},
    "Designing Data-Intensive Applications": {"author": "Martin Kleppmann", "available": 1, "issued_to": []},
}


def _find_book_key(title):
    """Find exact book key by case-insensitive exact or partial match."""
    query = title.strip().lower()
    for book_title in BOOKS:
        if book_title.lower() == query or query in book_title.lower():
            return book_title
    return None


@tool
def search_book(title: str) -> str:
    """Search for books in the library catalog by title."""
    query = title.strip().lower()
    matches = [
        f"{name} by {info['author']} (Available: {info['available']})"
        for name, info in BOOKS.items()
        if query in name.lower()
    ]
    if not matches:
        return f"No books found matching '{title}'."
    return "\n".join(matches)


@tool
def check_availability(title: str) -> str:
    """Check how many copies of a book are currently available."""
    key = _find_book_key(title)
    if not key:
        return f"Book '{title}' not found in catalog."
    info = BOOKS[key]
    return f"'{key}' has {info['available']} available copy/copies."


@tool
def issue_book(title: str, student_name: str) -> str:
    """Issue a copy of a book to a student if at least one copy is available."""
    key = _find_book_key(title)
    if not key:
        return f"Book '{title}' not found in catalog."
    info = BOOKS[key]
    if info["available"] <= 0:
        return f"'{key}' is currently out of stock."
    info["available"] -= 1
    info["issued_to"].append(student_name.strip())
    return f"Issued '{key}' to {student_name.strip()}. Remaining copies: {info['available']}"


@tool
def return_book(title: str, student_name: str) -> str:
    """Return a previously issued book from a student back to the library."""
    key = _find_book_key(title)
    if not key:
        return f"Book '{title}' not found in catalog."
    info = BOOKS[key]
    student = student_name.strip()
    if student not in info["issued_to"]:
        return f"No record of '{key}' being issued to {student}."
    info["issued_to"].remove(student)
    info["available"] += 1
    return f"Returned '{key}' from {student}. Available copies: {info['available']}"


@wrap_model_call
def logging_middleware(request, handler):
    """Logs before and after each LLM call during agent execution."""
    print(f"[Middleware] Before LLM call | Messages in request: {len(request.messages)}")
    response = handler(request)
    print("[Middleware] After LLM call  | Model responded")
    return response


def print_message_history(messages):
    """Inspect message history to observe tool calls and tool responses."""
    print("\n--- Message History Inspection ---")
    for idx, msg in enumerate(messages, start=1):
        role = getattr(msg, "type", type(msg).__name__)
        tool_calls = getattr(msg, "tool_calls", None)
        if tool_calls:
            print(f"{idx}. [{role}] Tool Calls: {tool_calls}")
        else:
            print(f"{idx}. [{role}] {msg.content}")


def build_agent():
    """Create the Library Assistant Agent with all tools and logging middleware."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set in environment or .env file.")

    llm = init_chat_model("groq:openai/gpt-oss-20b", api_key=api_key, temperature=0.0)
    tools = [search_book, check_availability, issue_book, return_book]
    return create_agent(
        model=llm,
        tools=tools,
        middleware=[logging_middleware],
        system_prompt="You are a helpful Library Assistant. Use tools to search, check availability, issue, and return books.",
    )


def main():
    try:
        agent = build_agent()
    except Exception as err:
        print("Agent setup error:", err)
        return

    sample_prompts = [
        "Search for Clean Code and check its availability.",
        "Issue Clean Code to Rahul, then check availability, then return Clean Code from Rahul.",
    ]

    for prompt in sample_prompts:
        print(f"\n=== Prompt: {prompt} ===")
        result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
        print("Final Answer:", result["messages"][-1].content)
        print_message_history(result["messages"])

    while True:
        user_q = input("\nAsk Library Assistant (or 'exit'): ").strip()
        if user_q.lower() == "exit":
            break
        if not user_q:
            continue
        result = agent.invoke({"messages": [{"role": "user", "content": user_q}]})
        print("Answer:", result["messages"][-1].content)
        print_message_history(result["messages"])


if __name__ == "__main__":
    main()
