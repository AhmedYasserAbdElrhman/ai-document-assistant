import tiktoken

def estimate_input_tokens(messages: list[dict], encoding_name: str, message_framing_tokens: int) -> int:
    encoding = tiktoken.get_encoding(encoding_name)
    result = 0
    for message in messages:
        content = message["content"]
        content_tokens = len(encoding.encode(content))
        role = message["role"]
        role_tokens = len(encoding.encode(role))
        message_tokens = content_tokens + role_tokens + message_framing_tokens
        result += message_tokens
    return result
system_prompt = "Summarize the text in one sentence."
system_message = {
    "role": "system",
    "content": system_prompt
}

estimate_input_tokens([system_message, system_message], encoding_name="o200k_harmony", message_framing_tokens=3)

