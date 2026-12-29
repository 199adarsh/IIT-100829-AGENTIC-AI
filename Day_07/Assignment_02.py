# Day 07 - Assignment 02: Banking Assistant Agent
# Implements @tool functions, logging middleware, and message history inspection.

import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
from langchain.chat_models import init_chat_model
from langchain.tools import tool

load_dotenv()

# Sample in-memory bank accounts
ACCOUNTS = {
    "ACC101": {
        "holder": "Aarav Sharma",
        "balance": 5000.0,
        "transactions": ["Initial deposit: +5000.00"],
    },
    "ACC102": {
        "holder": "Priya Nair",
        "balance": 12000.0,
        "transactions": ["Initial deposit: +12000.00"],
    },
}


@tool
def check_balance(account_id: str) -> str:
    """Check the current balance of a bank account."""
    acc = ACCOUNTS.get(account_id.strip().upper())
    if not acc:
        return f"Account {account_id} not found."
    return f"Account {account_id.upper()} ({acc['holder']}) Balance: Rs. {acc['balance']:.2f}"


@tool
def deposit_money(account_id: str, amount: float) -> str:
    """Deposit a positive amount of money into a bank account."""
    acc = ACCOUNTS.get(account_id.strip().upper())
    if not acc:
        return f"Account {account_id} not found."
    if amount <= 0:
        return "Deposit amount must be greater than zero."
    acc["balance"] += amount
    acc["transactions"].append(f"Deposit: +{amount:.2f} | Balance: {acc['balance']:.2f}")
    return f"Deposited Rs. {amount:.2f} into {account_id.upper()}. New Balance: Rs. {acc['balance']:.2f}"


@tool
def withdraw_money(account_id: str, amount: float) -> str:
    """Withdraw a positive amount of money from a bank account if balance is sufficient."""
    acc = ACCOUNTS.get(account_id.strip().upper())
    if not acc:
        return f"Account {account_id} not found."
    if amount <= 0:
        return "Withdrawal amount must be greater than zero."
    if amount > acc["balance"]:
        return f"Insufficient balance. Current Balance: Rs. {acc['balance']:.2f}"
    acc["balance"] -= amount
    acc["transactions"].append(f"Withdraw: -{amount:.2f} | Balance: {acc['balance']:.2f}")
    return f"Withdrew Rs. {amount:.2f} from {account_id.upper()}. New Balance: Rs. {acc['balance']:.2f}"


@tool
def transaction_history(account_id: str) -> str:
    """Display recent transactions for a bank account."""
    acc = ACCOUNTS.get(account_id.strip().upper())
    if not acc:
        return f"Account {account_id} not found."
    recent = acc["transactions"][-5:]
    return f"Recent transactions for {account_id.upper()}:\n" + "\n".join(recent)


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
    """Create the Banking Assistant Agent with all tools and logging middleware."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set in environment or .env file.")

    llm = init_chat_model("groq:openai/gpt-oss-20b", api_key=api_key, temperature=0.0)
    tools = [check_balance, deposit_money, withdraw_money, transaction_history]
    return create_agent(
        model=llm,
        tools=tools,
        middleware=[logging_middleware],
        system_prompt="You are a helpful Banking Assistant. Use tools for balance, deposit, withdrawal, and history.",
    )


def main():
    try:
        agent = build_agent()
    except Exception as err:
        print("Agent setup error:", err)
        return

    sample_prompts = [
        "Check the balance for ACC101, deposit 1500, and show transaction history.",
        "Withdraw 500 from ACC101 and check the updated balance.",
    ]

    for prompt in sample_prompts:
        print(f"\n=== Prompt: {prompt} ===")
        result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
        print("Final Answer:", result["messages"][-1].content)
        print_message_history(result["messages"])

    while True:
        user_q = input("\nAsk Banking Assistant (or 'exit'): ").strip()
        if user_q.lower() == "exit":
            break
        if not user_q:
            continue
        result = agent.invoke({"messages": [{"role": "user", "content": user_q}]})
        print("Answer:", result["messages"][-1].content)
        print_message_history(result["messages"])


if __name__ == "__main__":
    main()
