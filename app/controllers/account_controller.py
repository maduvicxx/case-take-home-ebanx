from fastapi import Response
from app.models.event import Event
from app.services.account_services import AccountService

class AccountController:
    @staticmethod
    def reset():
        AccountService.reset()
        
        return Response(content="OK", status_code=200)

    @staticmethod
    def get_balance(account_id: int):
        account = AccountService.get_balance(account_id)
        
        if not account:
            return Response(content="0", status_code=404)
        
        return account["balance"]

    @staticmethod
    def handle_event(event: Event):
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
        
        return Response(content="Invalid event type", status_code=400)