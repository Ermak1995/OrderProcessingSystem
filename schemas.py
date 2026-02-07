from pydantic import BaseModel

class OrderCreateSchema(BaseModel):
    order_id: int
    user_id: int
    amount: float
    currency: str