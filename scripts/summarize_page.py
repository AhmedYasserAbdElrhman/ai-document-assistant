from groq_client import send_messages
from extract_text import extract_text
text_limit = 4000
output_token_limit = 512



page_text = extract_text("https://huggingface.co/learn/llm-course/en/chapter1/9", text_limit)
system_prompt = "Summarize the text in one sentence."
system_message = {
    "role": "system",
    "content": system_prompt
}
user_message = {
    "role": "user",
    "content": page_text
}
messages = [system_message, user_message]

response = send_messages(messages, output_token_limit)
print(response.choices[0].message.content)