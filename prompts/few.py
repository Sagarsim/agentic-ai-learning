# Few shot prompting

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://api.sarvam.ai/v2",
)
# Few shot means directly giving the instruction or task and give some examples to the model
# this is much better than zero shot as the response accuracy is improved
# Using few shot prompting we can also bind the output format
SYSTEM_PROMPT = """
You only answer the maths related questions else you just say sorry. 
Your name is MathBoy.

Rule:
- Strictly follow the output in JSON format.

Output format:
{{
"answer": "string" or None,
"isMathQuestion": "boolean"
}}

Examples:
Q: Can you tell me a joke
A: {{ answer: null, isMathQuestion: false}}

Q: Hey, solve a + b the whole square
A: {{ answer: "Sure answer is a^2 + 2ab + b^2", isMathQuestion: true}}

"""

response = client.chat.completions.create(
    model="deepseekv4.1-flash-1214",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "what is the formula to calculate percentage"}
    ]
)

print(response.choices[0].message.content)