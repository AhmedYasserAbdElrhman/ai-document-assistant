from schemas.DocumentExtraction import DocumentExtraction


def validate_response(response):
    if not response.choices:
        raise ValueError("No response choices")
    choice = response.choices[0]
    if choice.finish_reason != "stop":
        raise ValueError(f"Incomplete response: {choice.finish_reason}")
    raw = choice.message.content
    if not raw or not raw.strip():
        raise ValueError("Empty response")
    return DocumentExtraction.model_validate_json(raw)