from fastapi import APIRouter, Response
from app.data import data

router = APIRouter()

@router.get("/balance")
def get_balance(account_id: int):
    account = data.get(account_id)

    if not account:
        return Response(content="0", status_code=404, media_type="application/json")

    return {"account_id": account_id, "balance": account["balance"]}
