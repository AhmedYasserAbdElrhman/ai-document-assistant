from pydantic import BaseModel, ConfigDict

class DocumentExtraction(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    title: str | None
    summary: str
    key_points: list[str]
