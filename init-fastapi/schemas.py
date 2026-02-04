from enum import Enum
from pydantic import BaseModel, Field
from random import randint


def random_destination() -> int:
    return randint(12000, 12999)


class Shipment(BaseModel):
    content: str = Field(
        description="Description of the shipment content", max_length=50
    )
    weight: float = Field(
        description="Weight of the shipment in kilograms", ge=1, lt=20
    )
    destination: int = Field(
        description="Destination postal code. If not provided, a random postal code will be assigned",
        default_factory=random_destination,
    )


class ShipmentStatus(str, Enum):
    placed = "Placed"
    in_transit = "In Transit"
    delivered = "Delivered"
    out_for_delivery = "Out for delivery"


class BaseShipment(BaseModel):
    content: str
    weight: float
    destination: int


class ShipmentRead(BaseShipment):
    status: ShipmentStatus


class ShipmentCreate(BaseShipment):
    pass


class ShipmentUpdate(BaseModel):
    status: ShipmentStatus
