from sqlalchemy.orm import Session

from uuid import uuid4

from delivery_service.models.parcel import Parcel
from delivery_service.schemas.parcel import ParcelCreate


def create_parcel(db: Session, user_id: str, parcel: ParcelCreate) -> Parcel:
    """Создать посылку в БД."""

    parcel_obj = Parcel(
        id=str(uuid4()),
        user_id=user_id,
        name=parcel.name,
        weight=parcel.weight,
        type_id=parcel.type_id,
        content_value_usd=parcel.content_value_usd,
    )

    db.add(parcel_obj)
    db.commit()
    db.refresh(parcel_obj)

    return parcel_obj


def get_user_parcels(db: Session, user_id: str) -> list[Parcel]:
    """Получить все посылки пользователя."""

    return (
        db.query(Parcel)
        .filter(Parcel.user_id == user_id)
        .all()
    )


def get_parcel_by_id(db: Session, user_id: str, parcel_id: str) -> Parcel | None:
    """Получить одну посылку."""

    return (
        db.query(Parcel)
        .filter(
            Parcel.user_id == user_id,
            Parcel.id == parcel_id
        )
        .first()
    )


def delete_parcel(db: Session, user_id: str, parcel_id: str) -> bool:
    """Удалить посылку."""

    parcel = (
        db.query(Parcel)
        .filter(
            Parcel.user_id == user_id,
            Parcel.id == parcel_id
        )
        .first()
    )

    if not parcel:
        return False

    db.delete(parcel)
    db.commit()

    return True