from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://api.sarvam.ai/v2",
)

response = client.chat.completions.create(
    model="deepseekv4.1-flash-1214",
    messages=[
        {"role": "system", "content": "you are an expert at Maths. you will only answer maths related questions. If the question is not maths related just say sorry."},
        {"role": "user", "content": "can you solve a + b the whole square"}
    ]
)

print(response.choices[0].message.content)