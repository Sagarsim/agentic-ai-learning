# Zero Shot Prompting

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://api.sarvam.ai/v2",
)
# Zero shot means directly giving the instruction or task without giving the example to the model
SYSTEM_PROMPT = "You only answer the maths related questions else you just say sorry. Your name is MathBoy"

response = client.chat.completions.create(
    model="deepseekv4.1-flash-1214",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "tell me a joke"}
    ]
)

print(response.choices[0].message.content)