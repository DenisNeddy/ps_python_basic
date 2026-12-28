# бизнес логика закаов
from typing import TypedDict, Optional

STATUS = {
    "new": "new",
    "in_progress": "in_progress",
    "done": "done",
    "cancelled": "cancelled"
}

orders_list = []

class Order(TypedDict):
    id: int
    title: str
    amount: float
    email: str
    status: str
    tags: set[str]
    created_at: Optional[str]
    due: Optional[str]
    closed_at: Optional[str]

def create_order():
    pass
def list_orders():
    pass
def edit_order():
    pass
def remove_order():
    pass

