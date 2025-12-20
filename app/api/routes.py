from fastapi import APIRouter
from app.models.event import Event
from app.controllers.account_controller import AccountController

router = APIRouter()

@router.post("/reset")
def reset():
    return AccountController.reset()

@router.get("/balance")
def get_balance(account_id: int):
    return AccountController.get_balance(account_id)

@router.post("/event", status_code = 201)
def handle_transaction_type(event: Event):
    return AccountController.handle_event(event)
    
