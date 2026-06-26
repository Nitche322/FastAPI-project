from sqlalchemy import Column, String, Float
from delivery_service.database import Base


class Parcel(Base):
    __tablename__ = "parcels"

    id = Column(String, primary_key=True)
    user_id = Column(String, index=True, nullable=False)

    name = Column(String, nullable=False)
    weight = Column(Float, nullable=False)
    type_id = Column(String, nullable=False)
    content_value_usd = Column(Float, nullable=False)