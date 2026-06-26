from fastapi import APIRouter, Header, Depends, HTTPException
from sqlalchemy.orm import Session

from delivery_service.schemas.parcel import ParcelCreate
from delivery_service.services.parcel_service import (
    create_new_parcel,
    get_all_user_parcels,
    get_one_parcel,
    delete_user_parcel,
)
from delivery_service.database import get_db

router = APIRouter()


# ─────────────────────────────
# USER ID DEPENDENCY
# ─────────────────────────────
def get_user_id(x_user_id: str = Header(..., alias="X-User-Id")):
    return x_user_id


# ─────────────────────────────
# HEALTH CHECK
# ─────────────────────────────
@router.get("/parcels/health")
def health():
    return {"status": "parcels ok"}


# ─────────────────────────────
# CREATE PARCEL
# ─────────────────────────────
@router.post("/parcels")
def create_parcel_endpoint(
    parcel: ParcelCreate,
    user_id: str = Depends(get_user_id),
    db: Session = Depends(get_db),
):
    parcel_data = create_new_parcel(db, user_id, parcel)

    return {
        "parcel_id": parcel_data.id,
        "status": "created",
    }


# ─────────────────────────────
# GET ALL PARCELS
# ─────────────────────────────
@router.get("/parcels")
def get_parcels(
    user_id: str = Depends(get_user_id),
    db: Session = Depends(get_db),
):
    return get_all_user_parcels(db, user_id)


# ─────────────────────────────
# GET PARCEL BY ID
# ─────────────────────────────
@router.get("/parcels/{parcel_id}")
def get_parcel(
    parcel_id: str,
    user_id: str = Depends(get_user_id),
    db: Session = Depends(get_db),
):
    parcel = get_one_parcel(db, user_id, parcel_id)

    if not parcel:
        raise HTTPException(status_code=404, detail="Parcel not found")

    return parcel


# ─────────────────────────────
# DELETE PARCEL
# ─────────────────────────────
@router.delete("/parcels/{parcel_id}")
def delete_parcel_endpoint(
    parcel_id: str,
    user_id: str = Depends(get_user_id),
    db: Session = Depends(get_db),
):
    success = delete_user_parcel(db, user_id, parcel_id)

    if not success:
        raise HTTPException(status_code=404, detail="Parcel not found")

    return {"status": "deleted"}