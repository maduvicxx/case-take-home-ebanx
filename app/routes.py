from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def home():
    return "Account Manager"

@router.get("/balance")
def balance():
    return "Balance"