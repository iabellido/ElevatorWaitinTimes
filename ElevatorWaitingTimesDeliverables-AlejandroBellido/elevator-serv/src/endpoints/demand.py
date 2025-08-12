from typing import List
from fastapi import APIRouter, Request
from src.models.demand import demandModel,demandPKModel,demandNOPKModel
from src.dataaccess.demand import adddemand_DA
from src.dataaccess.demand import updatedemand_DA
from src.dataaccess.demand import deletedemand_DA
from src.dataaccess.demand import getdemandPK_DA
from src.dataaccess.demand import existdemand_DA
from src.dataaccess.demand import getdemandSF_DA
from src.dataaccess.demand import getdemandNOPK_DA
from src.dataaccess.demand import getdemandT_DA
from src.dataaccess.demand import existdemandT_DA
from src.dataaccess.demand import adddemandBatch_DA
from src.dataaccess.demand import updatedemandBatch_DA
from src.dataaccess.demand import deletedemandBatch_DA
from src.dataaccess.demand import deletedemandPK_DA
import logging
import configparser

config = configparser.ConfigParser()
config.read('conf/properties.ini')
#APIRouter crea el path troncal de operaciones para demand
router = APIRouter(
	prefix="/elevator/demand",
	tags=["demand"],
	responses={404: {"descripcion": "No se ecnontró"}},
)

@router.post("/")
async def adddemand(request: Request, demand: demandModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await adddemand_DA(demand,request.headers["USER"])
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.put("/{dayoftheweek}/{shift}/{at}")
async def updatedemand(request: Request, dayoftheweek: int,shift: int,at: str, demand: demandModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await updatedemand_DA(demand,request.headers["USER"])
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.delete("/{dayoftheweek}/{shift}/{at}")
async def deletedemand(request: Request, dayoftheweek: int,shift: int,at: str):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await deletedemand_DA(dayoftheweek,shift,at)
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.get("/{dayoftheweek}/{shift}/{at}")
async def getdemandPK(request: Request, dayoftheweek: int,shift: int,at: str):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await getdemandPK_DA(dayoftheweek,shift,at)
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.get("Existe/{dayoftheweek}/{shift}/{at}")
async def existdemand(request: Request, dayoftheweek: int,shift: int,at: str):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await existdemand_DA(dayoftheweek,shift,at)
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

@router.get("/SF/")
async def getdemandSF(request: Request):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await getdemandSF_DA()
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/NOPK/")
async def getdemandNOPK(request: Request, demand: demandNOPKModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await getdemandNOPK_DA(demand)
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/T/")
async def getdemandT(request: Request, demand: demandModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await getdemandT_DA(demand)
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/ExisteT/")
async def existdemandT(request: Request, demand: demandModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await existdemandT_DA(demand)
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/agregarLote/")
async def adddemandBatch(request: Request, demandList: List[demandModel]):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await adddemandBatch_DA(demandList, request.headers["USER"])
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/actualizarLote/")
async def updatedemandBatch(request: Request, demandList: List[demandModel]):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await updatedemandBatch_DA(demandList, request.headers["USER"])
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/eliminarLote/")
async def deletedemandBatch(request: Request, demandList: List[demandPKModel]):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await deletedemandBatch_DA(demandList)
	else:
		return {"estado": "NOTKN", "mensaje": "No está habilitado", "resultado": None }

@router.post("/eliminarPK/")
async def deletedemandPK(request: Request, demand: demandPKModel):
	if (not "TOKEN" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	elif (not "USER" in request.headers) and (config.get("seguridad", "tokenhabilitado")=="SI"):
		return {"estado": "NOTKN", "mensaje": "No autenticado", "resultado": None }
	if config.get("seguridad", "token")==request.headers["TOKEN"] or config.get("seguridad", "tokenhabilitado")=="NO":
		return await deletedemandPK_DA(demand.dayoftheweek,demand.shift,demand.at)
	else:
		return {"estado": "NOTKN", "mensaje": "No esta habilitado", "resultado": None }

