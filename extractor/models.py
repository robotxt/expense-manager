from typing import List, Optional
from pydantic import BaseModel
# from datetime import date


class Expense(BaseModel):
    date: Optional[str]
    vendor: str
    category: Optional[str]
    description: str
    amount: float
    tax: Optional[float]
    total: float
    payment_method: Optional[str]
    receipt_number: Optional[str]
    card_number: Optional[str]


class ExpenseReport(BaseModel):
    expenses: List[Expense]
