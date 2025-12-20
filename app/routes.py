from fastapi import APIRouter
from app.eventType import Event
from app.controller import accountController

router = APIRouter()

@router.post("/reset")
def reset():
    return accountController.reset()

@router.get("/balance")
def getBalance(account_id: int):
    return accountController.getBalance(account_id)

@router.post("/event", status_code = 201)
def handleTransactionType(event: Event):
    return accountController.handleEvent(event)
    
