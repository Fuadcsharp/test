from typing import Annotated

from fastapi import APIRouter, HTTPException, status, Depends

from app.api.schemas.shipment import ShipmentRead, ShipmentCreate, ShipmentUpdate
from app.database.models import Shipment
from ..dependencies import ShipmentServiceDep


from app.services.shipment import ShipmentService

router = APIRouter(prefix="/shipment",tags=["Shipment"])



@router.get("/",response_model=ShipmentRead)
async def get_shipment(id:int,service:ShipmentServiceDep):#session:SessionDep,service:ShipmentService
    shipment=await service.get(id)

    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Shipment with #{id} does not exist"
        )

    return shipment

"""
@app.patch("/shipment")
def patch_shipment(id:int, content: str|None=None, weight:float|None=None, status:str|None=None)->dict[str,Any]:
    shipment=shipments[id]
    if content:
        shipment["content"]=content
    if weight:
        shipment["weight"]=weight
    if status:
        shipment["status"]=status
    shipments[id]=shipment
    return shipment
"""

@router.patch("/",response_model=ShipmentRead)
async def patch_shipment(id:int,shipment_update:ShipmentUpdate,service:ShipmentServiceDep):
    """print("#" * 30)
    print("Model")
    print(shipment)
    print("#" * 30)
    print("Model without none values")
    print(shipment.model_dump(exclude_none=True))
    print("#" * 30)"""

    update=shipment_update.model_dump(exclude_none=True)
    if not update:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="No data provided to update")

    shipment = await service.update(id, shipment_update)
    return shipment


@router.post("/")
async def submit_shipment(shipment:ShipmentCreate,service:ShipmentServiceDep)->Shipment:
    return await service.add(shipment)




@router.delete("/")
async def delete_shipment(id:int,service:ShipmentServiceDep)->dict[str,str]:
    await service.delete(id)




    return {"detail":f"Shipment with #{id} is deleted!"}