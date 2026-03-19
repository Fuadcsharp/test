from pydantic import BaseModel
from pydantic import EmailStr

class BaseSeller(BaseModel):
    name: str
    email: EmailStr

class SellerRead(BaseSeller):
    pass
class SellerCreate(BaseSeller):
    password: str
