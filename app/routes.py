from fastapi import APIRouter, Response
from app.data import data
from pydantic import BaseModel

router = APIRouter()

class Event(BaseModel):
    type: str
    origin: str | None = None
    destination: str | None = None
    amount: int


@router.get("/balance")
def get_balance(account_id: int):
    account = data.get(str(account_id))

    if not account:
        return Response(content="0", status_code=404, media_type="application/json")
    
    return account["balance"]

@router.post("/event", status_code=201)
def handleTransactionType(event: Event):

    if event.type == "deposit":

        if event.destination not in data:
            data[event.destination] = {"id": event.destination, "balance": event.amount}

        else:
            data[event.destination]["balance"] += event.amount

        return {"destination": data[event.destination]}


    if event.type == "withdraw":

        if event.origin not in data:
            return Response(content="0", status_code=404, media_type="application/json")

        else:
            data[event.origin]["balance"] -= event.amount
        return {"origin": data[event.origin]}

    # if type == "transfer":