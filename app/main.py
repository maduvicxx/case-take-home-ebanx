from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return "Account Manager"

@app.get("/balance")
def balance():
    return "Balance"