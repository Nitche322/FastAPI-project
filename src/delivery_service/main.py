from fastapi import FastAPI
from delivery_service.api.parcels import router as parcels_router

app = FastAPI()

app.include_router(parcels_router)