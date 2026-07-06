from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from models import InventoryModel
def create_new_inventory(db: Session, warehouse_code: str, location: str):
    existing_inventory = db.query(InventoryModel).filter(
        InventoryModel.warehouse_code == warehouse_code.strip()
    ).first()
    if existing_inventory is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )
    new_inventory = InventoryModel(
        warehouse_code=warehouse_code.strip(),
        location=location.strip()
    )
    try:
        db.add(new_inventory)
        db.commit()
        db.refresh(new_inventory)
        return new_inventory
    except Exception as err:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Đã xảy ra lỗi hệ thống trong quá trình lưu dữ liệu."
        )