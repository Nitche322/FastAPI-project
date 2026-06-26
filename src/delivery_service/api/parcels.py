from fastapi import APIRouter, Header, Depends

from delivery_service.schemas.parcel import ParcelCreate
from delivery_service.repositories.parcel_repository import (
    create_parcel,
    get_user_parcels,
)

router = APIRouter()


def get_user_id(x_user_id: str = Header(..., alias="X-User-Id")):
    return x_user_id


@router.get("/parcels/health")
def health():
    return {"status": "parcels ok"}


@router.post("/parcels")
def create_parcel_endpoint(
    parcel: ParcelCreate,
    user_id: str = Depends(get_user_id),
):
    parcel_data = create_parcel(user_id, parcel)

    return {
        "parcel_id": parcel_data["id"],
        "status": "created",
    }

@router.get("/parcels")
def get_parcels(
    user_id: str = Depends(get_user_id),
):
    return get_user_parcels(user_id)