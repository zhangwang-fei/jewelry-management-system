from pydantic import BaseModel


class ProductBase(BaseModel):
    sku: str
    name: str
    category: str
    brand: str = ""
    price: float
    stock: int
    monthly_sales: int = 0
    status: str = "平销"
    days_without_sale: int = 0


class ProductResponse(ProductBase):
    id: int
    store_id: int

    class Config:
        from_attributes = True
