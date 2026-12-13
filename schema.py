from fastapi import HTTPException
from pydantic import BaseModel, Field


class Product(BaseModel):
    name: str = Field(min_length=2)
    description: str = Field(min_length=1)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0.0)
    category: str = Field(min_length=1)
