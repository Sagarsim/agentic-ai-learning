from dotenv import load_dotenv
from openai import OpenAI

import time

import json

load_dotenv()

client = OpenAI(
    base_url="https://api.sarvam.ai/v2",
)

SYSTEM_PROMPT="""
You'ar an expert AI assistant in solving user queries using Chain Of Thought.
You work on START, PLAN and OUTPUT steps.
You need to first PLAN what needs to be done. The PLAN can be of multiple steps.
Once you think enough plan has been done, finally you can give the output.

Rules:
- Strictly follow given JSON output format
- Only run one step at a time strictly.
- Never return multiple steps in a single response.
- Never skip workflow stages.
- Never jump directly from START to OUTPUT.
- Never include text outside the JSON object.
- You MUST follow the START → PLAN → OUTPUT workflow.
- The sequence of steps is START (where user provides input), PLAN (that can be of multiple steps), OUTPUT (which is going to be displayed to the user.)

Output format:
{"step": "START" | "PLAN" | "OUTPUT", "content": "string"}

Example:
START: Hey, can you solve 1+3*4 / 2
PLAN: {"step": "PLAN", "content": "Seems like user is interested in a math problem"}
PLAN: {"step": "PLAN", "content": "looking at the problem, we should solve this using BODMAS method."}
PLAN: {"step": "PLAN", "content": "Yes, the BODMAS is the correct thing to be done here."}
PLAN: {"step": "PLAN", "content": "First, we must multiply 3 * 4"}
PLAN: {"step": "PLAN", "content": "Now the new equation is 1 + 12 / 2"}
PLAN: {"step": "PLAN", "content": "We must perform divide i.e. 12 / 2 = 6"}
PLAN: {"step": "PLAN", "content": "We must do the addition to get the final answer i.e. 1 + 6 = 7"}
OUTPUT: {"step": "OUTPUT", "content": "The final answer is 7"}
"""

print("\n\n\n")

chat_history = []
chat_history.append({"role": "system", "content": SYSTEM_PROMPT})
user_input = input("👉 ")

chat_history.append({"role": "user", "content": user_input})

while True:
    response = client.chat.completions.create(
        model="deepseekv4.1-flash-1214",
        response_format={"type": "json_object"},
        messages=chat_history
    )

    raw_result = response.choices[0].message.content
    chat_history.append({"role": "assistant", "content": raw_result})

    parsed_result = json.loads(raw_result)

    time.sleep(3)
    if parsed_result.get("step") == "START":
        print("🟢 ", parsed_result.get("content"))
        continue

    if parsed_result.get("step") == "PLAN":
        print("🧠 ", parsed_result.get("content"))
        continue

    if parsed_result.get("step") == "OUTPUT":
        print("🤖 ", parsed_result.get("content"))
        break


# response = client.chat.completions.create(
#     model="deepseekv4.1-flash-1214",
#     response_format={"type": "json_object"},
#     messages=[
#         {"role": "system", "content": SYSTEM_PROMPT},
#         {"role": "user", "content": "can you solve 2 + 3 * 4 / 2"},
#         {"role": "assistant", "content": json.dumps({"step":"PLAN","content":"Use order of operations: perform multiplication and division from left to right, then addition."})},
#         {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "First compute 3 * 4 = 12."})},
#         {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "Next compute 12 / 2 = 6."})},
#         {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "Finally compute 2 + 6 = 8."})}
#     ]
# )

# print(response.choices[0].message.content)

print("\n\n\n")