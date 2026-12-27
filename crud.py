from sqlalchemy.orm import Session

import models
import schemas


def create_customer(db: Session, customer: schemas.CustomerCreate):

    db_customer = models.Customer(
        name=customer.name,
        email=customer.email,
        phone=customer.phone
    )

    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)

    return db_customer


def get_customer(db: Session, customer_id: int):

    return db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()



def create_account(db: Session, account: schemas.AccountCreate):

    db_account = models.Account(
        customer_id=account.customer_id,
        account_type=account.account_type
    )

    db.add(db_account)
    db.commit()
    db.refresh(db_account)

    return db_account


def get_account(db: Session, account_id: int):

    return db.query(models.Account).filter(
        models.Account.id == account_id
    ).first()


def get_accounts(db: Session):

    return db.query(models.Account).all()


def update_account(
    db: Session,
    account_id: int,
    updates: schemas.AccountUpdate
):

    db_account = get_account(db, account_id)

    if db_account is None:
        return None

    if updates.account_type is not None:
        db_account.account_type = updates.account_type

    if updates.status is not None:
        db_account.status = updates.status

    db.commit()
    db.refresh(db_account)

    return db_account


def delete_account(db: Session, account_id: int):

    db_account = get_account(db, account_id)

    if db_account is None:
        return None

    db.delete(db_account)
    db.commit()

    return db_account



def deposit(db: Session, account_id: int, amount: float):

    db_account = get_account(db, account_id)

    if db_account is None:
        return None, "Account not found"

    if amount <= 0:
        return None, "Amount must be greater than zero"

    if db_account.status != "active":
        return None, "Account is not active"

    db_account.balance += amount

    txn = models.Transaction(
        account_id=account_id,
        transaction_type="deposit",
        amount=amount,
        balance_after=db_account.balance
    )

    db.add(txn)
    db.commit()
    db.refresh(txn)

    return txn, None


def withdraw(db: Session, account_id: int, amount: float):

    db_account = get_account(db, account_id)

    if db_account is None:
        return None, "Account not found"

    if amount <= 0:
        return None, "Amount must be greater than zero"

    if db_account.status != "active":
        return None, "Account is not active"

    if db_account.balance < amount:
        return None, "Insufficient balance"

    db_account.balance -= amount

    txn = models.Transaction(
        account_id=account_id,
        transaction_type="withdraw",
        amount=amount,
        balance_after=db_account.balance
    )

    db.add(txn)
    db.commit()
    db.refresh(txn)

    return txn, None
