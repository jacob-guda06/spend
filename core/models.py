from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Expense:
    """Class that represents an Expense"""

    id: str
    date: str
    amount: int
    category: str
    note: Optional[str]
    update_at: str
    deleted_at: Optional[str]
