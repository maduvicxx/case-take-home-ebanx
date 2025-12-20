from fastapi import Response
from app.eventType import Event
from app.services import accountService

class accountController:
    @staticmethod
    def reset():
        accountService.reset()
        
        return Response(content="OK", status_code=200)

    @staticmethod
    def getBalance(account_id: int):
        account = accountService.getBalance(account_id)
        
        if not account:
            return Response(content="0", status_code=404)
        
        return account["balance"]

    @staticmethod
    def handleEvent(event: Event):
        if event.type == "deposit":
            return accountService.deposit(event)
            
        if event.type == "withdraw":
            result = accountService.withdraw(event)
            
            if not result:
                return Response(content="0", status_code=404)
            
            return result

        if event.type == "transfer":
            result = accountService.transfer(event)
            
            if not result:
                return Response(content="0", status_code=404)
            
            return result
        
        return Response(content="Invalid event type", status_code=400)