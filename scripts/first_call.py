from groq import Groq
import os
from IPython.display import Markdown, display
from dotenv import load_dotenv
load_dotenv()
api_key = os.environ.get("GROQ_API_KEY")

client = Groq(
    api_key=api_key
)
messages=[
        {
            "role": "system",
            "content": "You are concise assistant"
        },
        {
            "role": "user",
            "content": "Explain the importance of fast language models"
        }
    ]
messages2=[
    {
        "role": "user",
        "content": "Complete the following: Once upon a time there was a"
    }
]
chat_completion = client.chat.completions.create(
    messages=messages
    ,
    model="openai/gpt-oss-120b"
)
chat_completion2 = client.chat.completions.create(
    messages=messages2,
    model="openai/gpt-oss-120b"
)
print("=== Case 1: Fast language models ===")
print(chat_completion.choices[0].message.content)

print()
print("=== Case 2: Story opening ===")
print(chat_completion2.choices[0].message.content)