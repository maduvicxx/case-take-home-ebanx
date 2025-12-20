from pydantic import BaseModel

class Event(BaseModel):
    type: str
    origin: str | None = None
    destination: str | None = None
    amount: int