from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference


"""from .database1 import Database"""
from contextlib import asynccontextmanager
from app.database.session import create_db_tables


from app.api.router import master_router


@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    await create_db_tables()
    yield
app=FastAPI(lifespan=lifespan_handler)

app.include_router(master_router)


#from .database1 import shipments,save
"""db=Database()"""

"""@app.get("/shipment/latest")
def get_latest_shipment() -> dict[str, Any]:
    return db.get_latest()"""

"""
@app.get("/shipment/{field}")
def get_shipment_field(field:str, id:int)->dict[str,Any]:
    return{field:shipments[id][field]}
"""
"""
@app.get("/shipment/{id}")
def get_shipment(id:int)->dict[str,Any]:
    return shipments[id]
"""

"""
@app.get("/shipment/{id}")
def get_shipment(id:int)->Shipment:
    if id not in shipments:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Shipment with #{id} does not exist"
        )
    shipment=shipments[id]
    return Shipment(**shipment)
"""




"""@app.delete("/shipment")
def deleteAll():
    db.deleteAll()
    return {"detail": "Database deleted!"}"""


"""
@app.put("/shipment")
def shipment_update(id: int, content: str, weight: float, destination: int, status: ShipmentStatus) -> dict[str, Any]:
    shipments[id] = {
        "id": id,
        "weight": weight,
        "content": content,
        "destination": destination,
        "status": status,
    }
    save()
    return shipments[id]
"""

@app.get("/scalar",include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API"
    )
