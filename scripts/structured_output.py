from groq_client import send_messages
from pathlib import Path
OUTPUT_TOKEN_LIMIT = 512
project_root = Path(__file__).resolve().parent.parent
prompt_path = project_root / "prompts" / "extract_document.txt"
sample_path = project_root / "data" / "samples" / "workshop_registration.txt"
instructions = prompt_path.read_text(encoding="utf-8")
use_examples = True  # False = zero-shot, True = few-shot

if not use_examples:
    instructions = instructions.split("\nExample 1:", maxsplit=1)[0]
document_text = sample_path.read_text(encoding="utf-8")
system_prompt = {
    "role": "system",
    "content": instructions
}
user_prompt = {
    "role": "user",
    "content": document_text
}
messages = [
    system_prompt,
    user_prompt
]
response = send_messages(messages, OUTPUT_TOKEN_LIMIT)
print(response.choices[0].message.content)
print(response.usage)