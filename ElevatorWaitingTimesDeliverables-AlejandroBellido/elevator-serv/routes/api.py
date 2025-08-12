from fastapi import APIRouter
from src.endpoints import demand
from src.endpoints import standby

router = APIRouter()
router.include_router(demand.router)
router.include_router(standby.router)
