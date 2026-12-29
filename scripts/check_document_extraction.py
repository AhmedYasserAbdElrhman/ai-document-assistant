from schemas.DocumentExtraction import DocumentExtraction

from pydantic import ValidationError

test_cases = {
    "Valid nullable title":
        '{"title": null, "summary": "Workshop", "key_points": ["Free"]}',

    "Missing title":
        '{"summary": "Workshop", "key_points": ["Free"]}',

    "Extra field":
        '{"title": null, "summary": "Workshop", "key_points": [], "author": "Ahmed"}',

    "Wrong type":
        '{"title": null, "summary": "Workshop", "key_points": [123]}',

    "Malformed JSON":
        '{"title": null, "summary": "Workshop"'
}

for name, raw_json in test_cases.items():
    print(f"\n{name}")

    try:
        result = DocumentExtraction.model_validate_json(raw_json)
    except ValidationError as exc:
        print(exc.errors(include_input=False))
    else:
        print(result.model_dump())


data = {
    "title": None,
    "summary": "Workshop",
    "key_points": ("Free",)
}

# Lax mode: converts tuple to list
DocumentExtraction.model_validate(data, strict=False)

# Strict mode: rejects tuple
try:
    DocumentExtraction.model_validate(data, strict=True)
except ValidationError as exc:
    print(exc.errors(include_input=False))