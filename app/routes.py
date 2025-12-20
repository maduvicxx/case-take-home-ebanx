from fastapi import APIRouter, Response
from app.data import data
from pydantic import BaseModel

router = APIRouter()

class Event(BaseModel):
    type: str
    origin: str | None = None
    destination: str | None = None
    amount: int


@router.post("/reset")
def reset():
    data.clear()
    return Response(content="OK", status_code = 200)

@router.get("/balance")
def get_balance(account_id: int):
    account = data.get(str(account_id))

    if not account:
        return Response(content="0", status_code = 404)
    
    return account["balance"]

@router.post("/event", status_code = 201)
def handleTransactionType(event: Event):

    if event.type == "deposit":

        if event.destination not in data:
            data[event.destination] = {"id": event.destination, "balance": event.amount}

        else:
            data[event.destination]["balance"] += event.amount

        return {"destination": data[event.destination]}

    if event.type == "withdraw":

        if event.origin not in data:
            return Response(content="0", status_code=404)

        else:
            data[event.origin]["balance"] -= event.amount

        return {"origin": data[event.origin]}

    if event.type == "transfer":
        originId = str(event.origin)
        destinationId = str(event.destination)

        if originId not in data:
            return Response(content="0", status_code=404)

        if destinationId not in data:
            data[destinationId] = {"id": destinationId, "balance": 0}
        
        data[destinationId]["balance"] += event.amount
        data[originId]["balance"] -=event.amount

        return {"origin": data[originId], "destination": data[destinationId]}
