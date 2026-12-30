import tiktoken

def estimate_input_tokens(messages: list[dict], encoding_name: str, message_framing_tokens: int) -> int:
    result = 0
    for message in messages:
        content = message["content"]
        content_tokens = estimate_tokens_from(content, encoding_name)
        role = message["role"]
        role_tokens = estimate_tokens_from(role, encoding_name)
        message_tokens = content_tokens + role_tokens + message_framing_tokens
        result += message_tokens
    return result
def estimate_tokens_from(text: str, encoding_name: str) -> int:
        encoding = tiktoken.get_encoding(encoding_name)
        tokens = len(encoding.encode(text))
        return tokens

def calculate_reserved_tokens(
        input_tokens: int,
        output_token_limit: int,
        safety_margin: int
) -> int:
    total_budget = input_tokens + output_token_limit + safety_margin
    return total_budget

def validate_token_budget(
        total_reserved_tokens: int,
        output_token_limit: int,
        context_window: int,
        max_output_tokens: int,
        tokens_per_minute: int
) -> bool:
    condition1 = total_reserved_tokens <= context_window
    condition2 = total_reserved_tokens <= tokens_per_minute
    condition3 = output_token_limit <= max_output_tokens
    return condition1 and condition2 and condition3


