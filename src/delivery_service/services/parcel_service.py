from sqlalchemy.orm import Session

from delivery_service.repositories.parcel_repository import (
    create_parcel,
    get_user_parcels,
    get_parcel_by_id,
    delete_parcel,
)
from delivery_service.schemas.parcel import ParcelCreate


# ─────────────────────────────
# СОЗДАНИЕ ПОСЫЛКИ
# ─────────────────────────────
def create_new_parcel(db: Session, user_id: str, parcel: ParcelCreate):
    """
    Service: создать новую посылку.
    Просто прокидывает данные в repository.
    """
    return create_parcel(db, user_id, parcel)


# ─────────────────────────────
# ПОЛУЧИТЬ ВСЕ ПОСЫЛКИ
# ─────────────────────────────
def get_all_user_parcels(db: Session, user_id: str):
    """
    Service: получить все посылки пользователя.
    """
    return get_user_parcels(db, user_id)


# ─────────────────────────────
# ПОЛУЧИТЬ ОДНУ ПОСЫЛКУ
# ─────────────────────────────
def get_one_parcel(db: Session, user_id: str, parcel_id: str):
    """
    Service: получить одну посылку пользователя.
    """
    return get_parcel_by_id(db, user_id, parcel_id)


# ─────────────────────────────
# УДАЛИТЬ ПОСЫЛКУ
# ─────────────────────────────
def delete_user_parcel(db: Session, user_id: str, parcel_id: str):
    """
    Service: удалить посылку пользователя.
    """
    return delete_parcel(db, user_id, parcel_id)