from groq_client import send_messages
from pathlib import Path
import token_budget
import groq_config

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
input_token_estimation = token_budget.estimate_input_tokens(messages, groq_config.MODEL_ENCODING, groq_config.MESSAGE_FRAMING_TOKENS)
total_reserved_tokens = token_budget.calculate_reserved_tokens(input_token_estimation, OUTPUT_TOKEN_LIMIT, groq_config.TOKEN_SAFETY_MARGIN)
print("Input Token Estimation", input_token_estimation)
print("Total", total_reserved_tokens)
if token_budget.validate_token_budget(
    total_reserved_tokens=total_reserved_tokens,
    output_token_limit=OUTPUT_TOKEN_LIMIT,
    context_window=groq_config.MODEL_CONTEXT_WINDOW,
    max_output_tokens=groq_config.MODEL_MAX_OUTPUT_TOKENS,
    tokens_per_minute=groq_config.TOKENS_PER_MINUTE
) is False:
    raise ValueError("Token budget exceeds the allowed limits.")
response = send_messages(messages, OUTPUT_TOKEN_LIMIT)
print(response.choices[0].message.content)
print(response.usage)