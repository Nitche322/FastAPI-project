from pydantic import BaseModel, Field


class ParcelCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    weight: float = Field(..., gt=0)
    type_id: int = Field(..., gt=0)
    content_value_usd: float = Field(..., ge=0)