from fastapi import FastAPI, Depends, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import get_db
from inventories_services import create_new_inventory
app = FastAPI()
class InventoryCreate(BaseModel):
    warehouse_code: str
    location: str
@app.post("/inventories")
def create_inventory(new_inventory: InventoryCreate,db: Session = Depends(get_db)):
    inventory_record = create_inventory_service(
        db, 
        new_inventory.warehouse_code, 
        new_inventory.location
    )
    return {
        "message": "success",
        "data": inventory_record
    }