from pydantic import BaseModel, Field
from typing import Optional
class demandModel(BaseModel):
	dayoftheweek: int
	shift: int
	at: str
	floor: int

class demandPKModel(BaseModel):
	dayoftheweek: int
	shift: int
	at: str

class demandNOPKModel(BaseModel):
	floor: int
