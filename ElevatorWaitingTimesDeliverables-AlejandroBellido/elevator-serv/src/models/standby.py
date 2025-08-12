from pydantic import BaseModel, Field
from typing import Optional
class standbyModel(BaseModel):
	dayoftheweek: Optional[int] = None
	shift: Optional[int] = None
	at: Optional[str] = None
	to: Optional[str] = None
	seconds: Optional[int] = None
	floor: Optional[int] = None

class standbyPKModel(BaseModel):
	dayoftheweek: Optional[int] = None
	shift: Optional[int] = None
	at: Optional[str] = None

class standbyNOPKModel(BaseModel):
	to: Optional[str] = None
	seconds: Optional[int] = None
	floor: Optional[int] = None
