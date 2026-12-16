import requests
from bs4 import BeautifulSoup
from groq_client import send_messages

text_limit = 4000
output_token_limit = 512




def extract_text(url: str) -> str:
    request = requests.get(url=url)
    parsed_paged = BeautifulSoup(request.text, "html.parser")
    clean_text = parsed_paged.get_text("\n", strip=True)
    if len(clean_text) > text_limit:
        print(len(clean_text))
        raise SystemExit("Page is too long")
    return clean_text



page_text = extract_text("https://huggingface.co/learn/llm-course/en/chapter1/9")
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