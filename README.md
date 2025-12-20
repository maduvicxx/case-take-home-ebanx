
# TEST-CASE EBANX
API for processing financial events

## Description
This project is responsible for managing events and processing values, returning appropriate status codes (such as HTTP 404) for invalid inputs.

## Technologies Used
Python 3.12.3

## Framework and Librarys: 
FastAPI and Pydantic

## Dependency Management: 
Pip


<br><br><br>
# How to Execute the Project
Clone the repository:

```sh
git clone [https://github.com/maduvicxx/case-take-home-ebanx.git]
```

Navigate to the directory:
```sh
cd test-case
```
Activate the environment:
```sh
source venv/bin/activate
```

Install the dependencies:
```sh
pip install -r requirements.txt
```

Run API:
```sh
uvicorn main:app --reload
```
<br><br><br>

# Endpoints:
### 1. Reset State
Deletes all accounts and resets the database state.
- **Route:** `POST /reset`
- **Response:** `200 OK`

### 2. Get Account Balance
Returns the current balance for a specific account.
- **Route:** `GET /balance?account_id={id}`
- **Success Response:** `200 OK` with `{ "balance": 100 }`
- **Failure Response:** `404 Not Found` with `0` (or error message)

### 3. Process Event
Handles all financial transactions. The behavior depends on the `type` field.

**Route:** `POST /event`

| Event Type | Description | Sample Payload | Success Response (201) |
| :--- | :--- | :--- | :--- |
| **Deposit** | Adds funds to an account | `{"type": string, "destination": string, "amount": number}` | `{"destination": {"id": string, "balance": number}}` |
| **Withdraw** | Removes funds from an account | `{"type": string, "origin": string, "amount": number}` | `{"origin": {"id": string, "balance": number}}` |
| **Transfer** | Moves funds between accounts | `{"type": string, "origin": string, "amount": number, "destination": string}` | `{"origin": {"id": string, "balance": number}, "destination": {"id": string, "balance": number}}` |
