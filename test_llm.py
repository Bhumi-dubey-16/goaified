import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    temperature=0,
    messages=[
        {"role": "system", "content": "You are an HR helper. Answer in one short sentence."},
        {"role": "user", "content": "How many sick leaves do I get?"},
    ],
)

print(response.choices[0].message.content)