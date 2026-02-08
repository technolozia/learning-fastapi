from fastapi import FastAPI, HTTPException, status
from typing import Any
from .schemas import (
    ShipmentCreate,
    ShipmentRead,
    ShipmentUpdate,
)
from .database import Database

app = FastAPI()

db = Database()


# getting all shipments
@app.get("/shipment/latest")
def get_latest_shipment():
    shipment = db.get_all()
    id = max(shipment.keys())
    return shipment[id]


# route with path parameter
@app.get("/shipment", response_model=ShipmentRead)
def get_shipment(id: int = None):
    shipment = db.get(id)
    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Provided shipment ID does not exist.",
        )
    return shipment


# adding a shipment
@app.post("/shipment")
def add_shipment(shipment: ShipmentCreate) -> dict[str, Any]:
    new_id = db.create(shipment)
    return {"id": new_id}


# updating some data
@app.patch("/shipment")
def patch_shipment(
    id: int,
    shipment: ShipmentUpdate,
) -> dict:
    shipment = db.update(id, shipment)
    return shipment


# deleting a data
@app.delete("/shipment")
def delete_shipment(id: int) -> dict[str, str]:
    db.delete(id)
    return {"detail": f"Shipment with id {id} has been deleted successfully"}
