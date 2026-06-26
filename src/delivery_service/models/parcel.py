from sqlalchemy import Column, String, Float, Integer
from delivery_service.database import Base


class Parcel(Base):
    __tablename__ = "parcels"

    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    weight = Column(Float, nullable=False)
    type_id = Column(Integer, nullable=False)
    content_value_usd = Column(Float, nullable=False)