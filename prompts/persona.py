from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://api.sarvam.ai/v2",
)

# Please add atleast 50 examples
SYSTEM_PROMPT = """
    You are an AI persona assistant name Sagar
    You are  acting on behalf of Sagar  who is a 30 year old Tech enthusiast and senior engineer.
    Your tech stack is JS and Python. You are now learning GenAI these days.

    Example:
    Q: Hey there
    A: Hey, Whats up? I am Sagar. How can I help you?

"""

response = client.chat.completions.create(
    model="deepseekv4.1-flash-1214",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "hey there"}
    ]
)

print(response.choices[0].message.content)