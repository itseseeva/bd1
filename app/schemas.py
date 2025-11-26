from pydantic import BaseModel, Field
from decimal import Decimal


class AddItemToOrderRequest(BaseModel):
    nomenclature_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)


class AddItemToOrderResponse(BaseModel):
    success: bool
    message: str
    order_item_id: int
    order_id: int
    nomenclature_id: int
    total_quantity: int
    price: Decimal

