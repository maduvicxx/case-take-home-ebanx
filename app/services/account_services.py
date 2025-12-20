from app.database.data import data
from app.models.event import Event

class AccountService:
    @staticmethod
    def reset():
        data.clear()
    
    @staticmethod
    def get_balance(id: int):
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
        origin_id = str(event.origin)
        destination_id = str(event.destination)

        if origin_id not in data:
            return None
        
        if destination_id not in data:
            data[destination_id] = {"id": destination_id, "balance": 0}
        
        data[destination_id]["balance"] += event.amount
        data[origin_id]["balance"] -=event.amount

        return {"origin": data[origin_id], "destination": data[destination_id]}
