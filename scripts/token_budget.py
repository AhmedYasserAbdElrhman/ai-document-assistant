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

def calculate_reserved_tokens(
        input_tokens: int,
        output_token_limit: int,
        safety_margin: int
) -> int:
    total_budget = input_tokens + output_token_limit + safety_margin
    return total_budget