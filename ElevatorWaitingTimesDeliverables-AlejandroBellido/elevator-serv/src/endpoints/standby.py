from typing import List
from fastapi import APIRouter, Request
from src.models.standby import standbyModel,standbyPKModel,standbyNOPKModel
from src.dataaccess.standby import addstandby_DA
from src.dataaccess.standby import updatestandby_DA
from src.dataaccess.standby import deletestandby_DA
from src.dataaccess.standby import getstandbyPK_DA
from src.dataaccess.standby import existstandby_DA
from src.dataaccess.standby import getstandbySF_DA
from src.dataaccess.standby import getstandbyNOPK_DA
from src.dataaccess.standby import getstandbyT_DA
from src.dataaccess.standby import existstandbyT_DA
from src.dataaccess.standby import addstandbyBatch_DA
from src.dataaccess.standby import updatestandbyBatch_DA
from src.dataaccess.standby import deletestandbyBatch_DA
from src.dataaccess.standby import deletestandbyPK_DA
import logging
import configparser

config = configparser.ConfigParser()
config.read('conf/properties.ini')
#APIRouter crea el path troncal de operaciones para standby
router = APIRouter(
	prefix="/elevator/standby",
	tags=["standby"],
	responses={404: {"descripcion": "No se ecnontró"}},
)

@router.post("/")
async def addstandby(request: Request, standby: standbyModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await addstandby_DA(standby,request.headers["USER"])
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.put("/{dayoftheweek}/{shift}/{at}")
async def updatestandby(request: Request, dayoftheweek: int,shift: int,at: str, standby: standbyModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await updatestandby_DA(standby,request.headers["USER"])
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.delete("/{dayoftheweek}/{shift}/{at}")
async def deletestandby(request: Request, dayoftheweek: int,shift: int,at: str):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await deletestandby_DA(dayoftheweek,shift,at)
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.get("/{dayoftheweek}/{shift}/{at}")
async def getstandbyPK(request: Request, dayoftheweek: int,shift: int,at: str):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await getstandbyPK_DA(dayoftheweek,shift,at)
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.get("Existe/{dayoftheweek}/{shift}/{at}")
async def existstandby(request: Request, dayoftheweek: int,shift: int,at: str):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await existstandby_DA(dayoftheweek,shift,at)
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.get("/SF/")
async def getstandbySF(request: Request):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await getstandbySF_DA()
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/NOPK/")
async def getstandbyNOPK(request: Request, standby: standbyNOPKModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await getstandbyNOPK_DA(standby)
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/T/")
async def getstandbyT(request: Request, standby: standbyModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await getstandbyT_DA(standby)
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/ExisteT/")
async def existstandbyT(request: Request, standby: standbyModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await existstandbyT_DA(standby)
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/agregarLote/")
async def addstandbyBatch(request: Request, standbyList: List[standbyModel]):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await addstandbyBatch_DA(standbyList, request.headers["USER"])
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/actualizarLote/")
async def updatestandbyBatch(request: Request, standbyList: List[standbyModel]):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await updatestandbyBatch_DA(standbyList, request.headers["USER"])
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/eliminarLote/")
async def deletestandbyBatch(request: Request, standbyList: List[standbyPKModel]):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await deletestandbyBatch_DA(standbyList)
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/eliminarPK/")
async def deletestandbyPK(request: Request, standby: standbyPKModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await deletestandbyPK_DA(standby.dayoftheweek,standby.shift,standby.at)
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

