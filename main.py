from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
import crud

from database import engine, get_db, Base



Base.metadata.create_all(bind=engine)

app = FastAPI(title="Simple Banking Backend")


@app.get("/")
def home():
    return {
        "message": "Welcome to Simple Banking Backend"
    }



@app.post("/customers", response_model=schemas.CustomerOut)
def create_customer(
    customer: schemas.CustomerCreate,
    db: Session = Depends(get_db)
):
    existing_customer = db.query(models.Customer).filter(
        models.Customer.email == customer.email
    ).first()

    if existing_customer:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    return crud.create_customer(db, customer)


@app.get("/customers/{customer_id}", response_model=schemas.CustomerOut)
def read_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    customer = crud.get_customer(db, customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer



@app.post("/accounts", response_model=schemas.AccountOut)
def create_account(
    account: schemas.AccountCreate,
    db: Session = Depends(get_db)
):
    customer = crud.get_customer(db, account.customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return crud.create_account(db, account)


@app.get("/accounts", response_model=List[schemas.AccountOut])
def list_accounts(db: Session = Depends(get_db)):
    return crud.get_accounts(db)


@app.get("/accounts/{account_id}", response_model=schemas.AccountOut)
def read_account(
    account_id: int,
    db: Session = Depends(get_db)
):
    account = crud.get_account(db, account_id)

    if account is None:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    return account


@app.put("/accounts/{account_id}", response_model=schemas.AccountOut)
def update_account(
    account_id: int,
    updates: schemas.AccountUpdate,
    db: Session = Depends(get_db)
):
    account = crud.update_account(db, account_id, updates)

    if account is None:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    return account


@app.delete("/accounts/{account_id}")
def delete_account(
    account_id: int,
    db: Session = Depends(get_db)
):
    account = crud.delete_account(db, account_id)

    if account is None:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    return {
        "message": "Account deleted successfully"
    }



@app.post(
    "/accounts/{account_id}/deposit",
    response_model=schemas.TransactionOut
)
def deposit_money(
    account_id: int,
    txn: schemas.TransactionCreate,
    db: Session = Depends(get_db)
):
    transaction, error = crud.deposit(
        db,
        account_id,
        txn.amount
    )

    if error:
        raise HTTPException(
            status_code=400,
            detail=error
        )

    return transaction



@app.post(
    "/accounts/{account_id}/withdraw",
    response_model=schemas.TransactionOut
)
def withdraw_money(
    account_id: int,
    txn: schemas.TransactionCreate,
    db: Session = Depends(get_db)
):
    transaction, error = crud.withdraw(
        db,
        account_id,
        txn.amount
    )

    if error:
        raise HTTPException(
            status_code=400,
            detail=error
        )

    return transaction



@app.get(
    "/accounts/{account_id}/transactions",
    response_model=List[schemas.TransactionOut]
)
def account_transactions(
    account_id: int,
    db: Session = Depends(get_db)
):
    account = crud.get_account(db, account_id)

    if account is None:
        raise HTTPException(
            status_code=404,
            detail="Account not found"
        )

    return account.transactions