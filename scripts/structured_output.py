from summarize_page import extract_text
from groq_client import send_messages
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
prompt_path = project_root / "prompts" / "extract_document.txt"
instructions = prompt_path.read_text(encoding="utf-8")
vauge_system_instructions = "Tell me about this document."
system_prompt = {
    "role": "system",
    "content": vauge_system_instructions
}
url = "https://papers.nips.cc/paper/7181-attention-is-all-you-need"
user_prompt = {
    "role": "user",
    "content": extract_text(url)
}
messages = [
    system_prompt,
    user_prompt
]
response = send_messages(messages, 512)
print(response.choices[0].message.content)