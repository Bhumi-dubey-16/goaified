import os
from dotenv import load_dotenv
from groq import Groq
import json
import tools
from search import search

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def search_policy(question):
    rows = search(question)
    return [{"doc": row[1], "section": row[2], "content": row[3]} for row in rows]

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_leave_balance",
            "description": "Get an employee's leave: total days, days used and days left.",
            "parameters": {
                "type": "object",
                "properties": {
                    "emp_id": {"type": "string", "description": "Employee ID, like E102"},
                },
                "required": ["emp_id"],
            },
        },
    },
        {
        "type": "function",
        "function": {
            "name": "get_employee",
            "description": "Get an employee's name, email, phone and department.",
            "parameters": {
                "type": "object",
                "properties": {
                    "emp_id": {"type": "string", "description": "Employee ID, like E102"},
                },
                "required": ["emp_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_ticket_status",
            "description": "Get a support ticket's employee ID, issue and status.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticket_id": {"type": "string", "description": "Ticket ID, like T205"},
                },
                "required": ["ticket_id"],
            },
        },
    },
        {
        "type": "function",
        "function": {
            "name": "search_policy",
            "description": "Search company policies: leave, expenses, laptops, passwords, work from home.",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "What to look up in the policies"},
                },
                "required": ["question"],
            },
        },
    },
]

FUNCTIONS = {
    "get_leave_balance": tools.get_leave_balance,
    "get_employee": tools.get_employee,
    "get_ticket_status": tools.get_ticket_status,
    "search_policy": search_policy,
}

messages = [
    {"role": "system", "content": (
        "You are an HR assistant. Answer only from tool results. "
        "Never invent links, emails, phone numbers or steps. "
        "If the information isn't there, say you don't know. "
        "Keep answers short and in structured manner use pointers ,spaces ,para,breaks so answer looks refined."
    )},
      {"role": "user", "content": "How many of E102's leave days can be carried forward?"},
]

for round_number in range(1, 6):          # at most 5 rounds
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b", temperature=0, messages=messages, tools=TOOLS,
    )
    message = response.choices[0].message

    if not message.tool_calls:            # no tool wanted, so it's the answer
        print("Answer:", message.content)
        break

    messages.append(message)

    for call in message.tool_calls:       # run every tool it asked for
        function = FUNCTIONS[call.function.name]
        inputs = json.loads(call.function.arguments)
        result = function(**inputs)
        print("Round", round_number, call.function.name, inputs, "->", result)
        messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
else:
    print("Stopped after 5 rounds.")