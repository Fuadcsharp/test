from pydantic import BaseModel, Field
from random import randint
from datetime import datetime
from app.database.models import ShipmentStatus

def random_destination():
    return randint(0, 100)

class BaseShipment(BaseModel):
    content: str = Field(max_length=30)
    weight: float = Field(description="add kilograms", le=25, ge=1)

    destination: int | None = Field(default_factory=random_destination)

class ShipmentRead(BaseShipment):
    id: int
    status: ShipmentStatus
    estimated_delivery: datetime

class ShipmentCreate(BaseShipment):
    pass

class ShipmentUpdate(BaseModel):
    status: ShipmentStatus | None = Field(default=None)
    estimated_delivery: datetime | None = Field(default=None)
