from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class OrderData(BaseModel):
    order_date: datetime
    article: int
    product_name: str
    status: str
    price: Decimal = Field(ge=0)