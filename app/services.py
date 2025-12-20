from app.data import data
from app.eventType import Event
from fastapi import Response

class AccountService:
    @staticmethod
    def reset():
        data.clear()
    
    @staticmethod
    def getBalance(id: int):
        account = data.get(str(id))
        
        return account
        
    @staticmethod
    def deposit(event: Event):
        if event.destination not in data:
            data[event.destination] = {"id": event.destination, "balance": event.amount}
            
        else:
            data[event.destination]["balance"] += event.amount
        
        return {"destination": data[event.destination]}
    
    @staticmethod
    def withdraw(event: Event):
        if event.origin not in data:
            return None
        
        data[event.origin]["balance"] -= event.amount
            
        return {"origin": data[event.origin]}
    
    @staticmethod
    def transfer(event: Event):
        originId = str(event.origin)
        destinationId = str(event.destination)

        if originId not in data:
            return None

        if destinationId not in data:
            data[destinationId] = {"id": destinationId, "balance": 0}
        
        data[destinationId]["balance"] += event.amount
        data[originId]["balance"] -=event.amount

        return {"origin": data[originId], "destination": data[destinationId]}