from fastapi import FastAPI, HTTPException, status
from typing import Any
from .schemas import (
    Shipment,
    ShipmentCreate,
    ShipmentRead,
    ShipmentStatus,
    ShipmentUpdate,
)

app = FastAPI()

shipments = {
    12301: {"weight": 0.5, "content": "Books", "status": "Delivered"},
    12302: {"weight": 1.2, "content": "Electronics", "status": "In Transit"},
    12303: {"weight": 0.8, "content": "Clothing", "status": "Placed"},
    12304: {"weight": 2.5, "content": "Furniture", "status": "Delivered"},
    12305: {"weight": 0.3, "content": "Documents", "status": "In Transit"},
    12306: {"weight": 1.0, "content": "Toys", "status": "Delivered"},
    12307: {"weight": 3.0, "content": "Appliances", "status": "Placed"},
    12308: {"weight": 0.7, "content": "Books", "status": "In Transit"},
    12309: {"weight": 1.5, "content": "Sports Equipment", "status": "Delivered"},
    12310: {"weight": 0.9, "content": "Jewelry", "status": "Placed"},
}


@app.get("/shipment/latest")
def get_latest_shipment():
    id = max(shipments.keys())
    return shipments[id]


# route with path parameter
@app.get("/shipment", response_model=ShipmentRead)
def get_shipment(id: int = None):
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Provided shipment ID does not exist.",
        )
    return shipments[id]


# route with query parameter
# @app.get("/shipment")
# def get_shipment_query(id: int = None) -> dict:
#     if id is None:
#         return shipments
#     if id not in shipments:
#         return {"detail": "Provided shipment ID does not exist."}
#     return shipments[id]


# adding a shipment
@app.post("/shipment")
def add_shipment(shipment: ShipmentCreate) -> dict[str, Any]:
    new_id = max(shipments.keys()) + 1
    shipments[new_id] = {
        "weight": shipment.weight,
        "content": shipment.content,
        "destination": shipment.destination,
        "status": "Placed",
    }
    # return {"detail": f"New shipment with id #{new_id} is added"}
    return shipments[new_id]


# updating all the data
@app.put("/shipment")
def update_shipment(id: int, content: str, status: str, weight: float) -> dict:
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment with given id does not exist",
        )
    shipments[id] = {"weight": weight, "content": content, "status": status}
    return shipments[id]


# updating some data
@app.patch("/shipment")
def patch_shipment(
    id: int,
    # content: str | None = None,
    # status: str | None = None,
    # weight: float | None = None,
    body: ShipmentUpdate,
) -> dict:
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shipment with given id does not exist",
        )
    shipment = shipments[id]
    # if content:
    #     shipment["content"] = content
    # if status:
    #     shipment["status"] = status
    # if weight:
    #     shipment["weight"] = weight

    shipment.update(body)
    return shipments[id]


# deleting a data
@app.delete("/shipment")
def delete_shipment(id: int) -> dict[str, str]:
    shipments.pop(id)
    return {"detail": f"Shipment with id {id} has been deleted successfully"}
