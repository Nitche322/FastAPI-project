from uuid import uuid4

from delivery_service.schemas.parcel import ParcelCreate


# Временное хранилище.
# Позже вместо него будет PostgreSQL.
fake_db: dict[str, dict[str, dict]] = {}


def create_parcel(user_id: str, parcel: ParcelCreate) -> dict:
    """Создать посылку."""

    parcel_id = str(uuid4())

    if user_id not in fake_db:
        fake_db[user_id] = {}

    parcel_data = {
        "id": parcel_id,
        "name": parcel.name,
        "weight": parcel.weight,
        "type_id": parcel.type_id,
        "content_value_usd": parcel.content_value_usd,
    }

    fake_db[user_id][parcel_id] = parcel_data

    return parcel_data


def get_user_parcels(user_id: str) -> list[dict]:
    """Получить все посылки пользователя."""

    return list(fake_db.get(user_id, {}).values())