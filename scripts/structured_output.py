from groq_client import send_messages
from pathlib import Path
import token_budget
import groq_config
from pydantic import ValidationError
import json
from schemas.DocumentExtraction import DocumentExtraction
import schemas.local_validation
from groq import APIError
OUTPUT_TOKEN_LIMIT = 512
project_root = Path(__file__).resolve().parent.parent
prompt_path = project_root / "prompts" / "extract_document.txt"
sample_path = project_root / "data" / "samples" / "mobile_app_release.txt"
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

schema = DocumentExtraction.model_json_schema()
response_format = {
    "type": "json_schema",
    "json_schema": {
        "name": "document_extraction_schema",
        "strict": True,
        "schema": schema
    }
}
print("Response format", json.dumps(response_format, indent=2))
response_format_text = json.dumps(response_format)
response_format_tokens = token_budget.estimate_tokens_from(
    response_format_text,
    groq_config.MODEL_ENCODING,
)
message_token_estimation = token_budget.estimate_input_tokens(
    messages,
    groq_config.MODEL_ENCODING,
    groq_config.MESSAGE_FRAMING_TOKENS,
)
input_token_estimation = (
    message_token_estimation + response_format_tokens
)
total_reserved_tokens = token_budget.calculate_reserved_tokens(input_token_estimation, OUTPUT_TOKEN_LIMIT, groq_config.TOKEN_SAFETY_MARGIN)
print("Message Token Estimation:", message_token_estimation)
print("Response Format Tokens:", response_format_tokens)
print("Input Token Estimation:", input_token_estimation)
print("Total Reserved Tokens:", total_reserved_tokens)
if token_budget.validate_token_budget(
    total_reserved_tokens=total_reserved_tokens,
    output_token_limit=OUTPUT_TOKEN_LIMIT,
    context_window=groq_config.MODEL_CONTEXT_WINDOW,
    max_output_tokens=groq_config.MODEL_MAX_OUTPUT_TOKENS,
    tokens_per_minute=groq_config.TOKENS_PER_MINUTE
) is False:
    raise ValueError("Token budget exceeds the allowed limits.")



try:
    response = send_messages(
    messages,
    OUTPUT_TOKEN_LIMIT,
    response_format=response_format,
    )
    result = schemas.local_validation.validate_response(response)
except ValidationError as exc:
    for err in exc.errors(include_input=False):
        print(err)
except ValueError as val_error:
    print(val_error)
except APIError as api_error:
    print(api_error)
else:
    print(response.choices[0].message.content)
    print(result.model_dump())
    print(response.usage)