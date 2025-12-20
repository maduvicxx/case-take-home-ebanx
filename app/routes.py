from fastapi import APIRouter, Response
from app.data import data
from app.eventType import Event
from app.services import AccountService

router = APIRouter()

@router.post("/reset")
def reset():
    AccountService.reset()
    return Response(content="OK", status_code = 200)

@router.get("/balance")
def getBalance(account_id: int):
    
    account = AccountService.getBalance(account_id)

    if not account:
        return Response(content="0", status_code = 404)
    
    return account["balance"]

@router.post("/event", status_code = 201)
def handleTransactionType(event: Event):

    if event.type == "deposit":
        return AccountService.deposit(event)
        
    if event.type == "withdraw":
        result = AccountService.withdraw(event)

        if not result:
            return Response(content="0", status_code=404)
        
        return result

    if event.type == "transfer":
        result = AccountService.transfer(event)

        if not result:
            return Response(content="0", status_code=404)
        
        return result
