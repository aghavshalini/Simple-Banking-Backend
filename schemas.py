from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class CustomerCreate(BaseModel):

    name: str
    email: EmailStr
    phone: Optional[str] = None


class CustomerOut(BaseModel):

    id: int
    name: str
    email: EmailStr
    phone: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class AccountCreate(BaseModel):

    customer_id: int
    account_type: str = "savings"


class AccountUpdate(BaseModel):

    account_type: Optional[str] = None
    status: Optional[str] = None


class AccountOut(BaseModel):

    id: int
    customer_id: int
    account_type: str
    balance: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class TransactionCreate(BaseModel):

    amount: float = Field(gt=0)


class TransactionOut(BaseModel):

    id: int
    account_id: int
    transaction_type: str
    amount: float
    balance_after: float
    created_at: datetime

    class Config:
        from_attributes = True
        