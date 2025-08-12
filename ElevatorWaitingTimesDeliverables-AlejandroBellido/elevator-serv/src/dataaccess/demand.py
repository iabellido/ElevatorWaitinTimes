from src.models.demand import demandModel,demandPKModel,demandNOPKModel
from src.dataaccess.llm import obtener_embeddings_openai_api
from src.dataaccess.connDB import conexion
from typing import List
from datetime import datetime
import psycopg2
import logging

async def adddemand_DA(demand: demandModel, user: str):
	json_data={}
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d'),)
		cursor.execute("SELECT * FROM fn_demandPK( %s, %s, %s)", datos)
		registros = cursor.fetchall()
		if (len(registros)==0):
			datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d') if demand.at else None,int(demand.floor), user)
			logging.info("Datos = " + str(datos))
			cursor.execute("SELECT * FROM fn_demandIns( %s, %s, %s, %s, %s)", datos)
			db.commit()
			row_headers=[x[0] for x in cursor.description] #get los headers
			registros = cursor.fetchall()
			if (len(registros)>0):
				for result in registros:
					json_data = dict(zip(row_headers,result))
				logging.info(json_data)
				return {"estado": "OK", "mensaje": "OK", "resultado": json_data}
			else:
				logging.info("No agregado ")
				return {"estado": "NOINS", "mensaje": "No Agregado", "resultado": None}
		else:
			logging.info("Registro existente ")
			return {"estado": "NORECEX", "mensaje": "Registro existente", "resultado": None}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def updatedemand_DA(demand: demandModel, user: str):
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d'),)
		cursor.execute("SELECT * FROM fn_demandPK( %s, %s, %s)", datos)
		registros = cursor.fetchall()
		if (len(registros)>0):
			datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d') if demand.at else None,int(demand.floor), user)
			logging.info("Datos = " + str(datos))
			cursor.execute("SELECT * FROM fn_demandUpd( %s, %s, %s, %s, %s)", datos)
			db.commit()
			logging.info("Actualizado ")
			return {"estado": "OK", "mensaje": "Actualizado", "resultado": None}
		else:
			logging.info("Registro no existe ")
			return {"estado": "NOREC", "mensaje": "Registro no existe", "resultado": None}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def deletedemand_DA(dayoftheweek: int,shift: int,at: str):
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(dayoftheweek),int(shift),datetime.strptime(at, '%Y-%m-%d'),)
		logging.info("Datos = " + str(datos))
		cursor.execute("SELECT * FROM fn_demandPK( %s, %s, %s)", datos)
		registros = cursor.fetchall()
		if (len(registros)>0):
			cursor.execute("SELECT * FROM fn_demandDel( %s, %s, %s)", datos)
			db.commit()
			logging.info("Eliminado ")
			return {"estado": "OK", "mensaje": "Eliminado", "resultado": None}
		else:
			logging.info("Registro no existe ")
			return {"estado": "NOREC", "mensaje": "Registro no existe", "resultado": None}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def getdemandPK_DA(dayoftheweek: int,shift: int,at: str):
	json_data={}
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (dayoftheweek,shift,at,)
		logging.info("Datos = " + str(datos))
		cursor.execute("SELECT * FROM fn_demandPK( %s, %s, %s)", datos)
		row_headers=[x[0] for x in cursor.description] #get los headers
		registros = cursor.fetchall()
		if (len(registros)>0):
			for result in registros:
				json_data = dict(zip(row_headers,result))
			logging.info(json_data)
			return {"estado": "OK", "mensaje": "OK", "resultado": json_data}
		else:
			logging.info("Registro no existe ")
			return {"estado": "NOREC", "mensaje": "Registro no existe", "resultado": None}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def existdemand_DA(dayoftheweek: int,shift: int,at: str):
	json_data={}
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(dayoftheweek),int(shift),datetime.strptime(at, '%Y-%m-%d'),)
		logging.info("Datos = " + str(datos))
		cursor.execute("SELECT * FROM fn_demandExist( %s, %s, %s)", datos)
		row_headers=[x[0] for x in cursor.description] #get los headers
		registros = cursor.fetchall()
		if (len(registros)>0):
			for result in registros:
				json_data = dict(zip(row_headers,result))
			logging.info(json_data)
			return {"estado": "OK", "mensaje": "OK", "resultado": json_data}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def getdemandSF_DA():
	json_data=[]
	try:
		db = conexion()
		cursor = db.cursor()
		cursor.execute("SELECT * FROM fn_demandSF()")
		row_headers=[x[0] for x in cursor.description] #get los headers
		registros = cursor.fetchall()
		if (len(registros)>0):
			for result in registros:
				json_data.append(dict(zip(row_headers,result)))
			logging.info(json_data)
			return {"estado": "OK", "mensaje": "OK", "resultado": json_data}
		else:
			logging.info("No existen registros ")
			return {"estado": "NOREC", "mensaje": "No existen registros", "resultado": None}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def getdemandNOPK_DA(demand: demandNOPKModel):
	json_data=[]
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(demand.floor),)
		cursor.execute("SELECT * FROM fn_demandNOPK( %s)", datos)
		row_headers=[x[0] for x in cursor.description] #get los headers
		registros = cursor.fetchall()
		if (len(registros)>0):
			for result in registros:
				json_data.append(dict(zip(row_headers,result)))
			logging.info(json_data)
			return {"estado": "OK", "mensaje": "OK", "resultado": json_data}
		else:
			logging.info("No existen registros ")
			return {"estado": "NOREC", "mensaje": "No existen registros", "resultado": None}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def getdemandT_DA(demand: demandModel):
	json_data=[]
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d') if demand.at else None,int(demand.floor),)
		cursor.execute("SELECT * FROM fn_demandT( %s, %s, %s, %s)", datos)
		row_headers=[x[0] for x in cursor.description] #get los headers
		registros = cursor.fetchall()
		if (len(registros)>0):
			for result in registros:
				json_data.append(dict(zip(row_headers,result)))
			logging.info(json_data)
			return {"estado": "OK", "mensaje": "OK", "resultado": json_data}
		else:
			logging.info("No existen registros ")
			return {"estado": "NOREC", "mensaje": "No existen registros", "resultado": None}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def existdemandT_DA(demand: demandModel):
	json_data={}
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d') if demand.at else None,int(demand.floor))
		cursor.execute("SELECT * FROM fn_demandExistT( %s, %s, %s, %s)", datos)
		row_headers=[x[0] for x in cursor.description] #Obtiene los headers
		registros = cursor.fetchall()
		if (len(registros)>0):
			for result in registros:
				json_data = dict(zip(row_headers,result))
			logging.info(json_data)
			return {"estado": "OK", "mensaje": "OK", "resultado": json_data}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def adddemandBatch_DA(demandList: List[demandModel], user: str):
	try:
		db = conexion()
		respuesta: str
		respuesta=""
		for demand in demandList:
			cursor = db.cursor()
			datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d'),)
			cursor.execute("SELECT * FROM fn_demandPK( %s, %s, %s)", datos)
			registros = cursor.fetchall()
			if (len(registros)==0):
				datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d') if demand.at else None,int(demand.floor), user)
				logging.info("Datos = " + str(datos))
				cursor.execute("SELECT * FROM fn_demandIns( %s, %s, %s, %s, %s)", datos)
				db.commit()
				registros = cursor.fetchall()
				if cursor.rowcount>0:
					logging.info("Agregado ")
					respuesta+="OK;"
				else:
					logging.info("No agregado ")
					respuesta+="NOINS;"
			else:
				logging.info("Registro existente ")
				respuesta+="NORECEX;"
		return {"estado": "OK", "mensaje": "Ejecutado", "resultado": respuesta}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def updatedemandBatch_DA(demandList: List[demandModel], user: str):
	try:
		db = conexion()
		respuesta: str
		respuesta=""
		for demand in demandList:
			cursor = db.cursor()
			datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d'),)
			cursor.execute("SELECT * FROM fn_demandPK( %s, %s, %s)", datos)
			registros = cursor.fetchall()
			if (len(registros)>0):
				datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d') if demand.at else None,int(demand.floor), user)
				logging.info("Datos = " + str(datos))
				cursor.execute("SELECT * FROM fn_demandUpd( %s, %s, %s, %s, %s)", datos)
				db.commit()
				registros = cursor.fetchall()
				logging.info("Actualizado ")
				respuesta+="OK;"
			else:
				logging.info("Registro no existe ")
				respuesta+="NOREC;"
		return {"estado": "OK", "mensaje": "Actualizado", "resultado": respuesta}
	except Exception as e:
		logging.info("Error " + str(e))
		respuesta+="NOOK;"
	finally:
		cursor.close()
		db.close()

async def deletedemandBatch_DA(demandList: List[demandPKModel]):
	try:
		respuesta: str
		respuesta=""
		db = conexion()
		for demand in demandList:
			cursor = db.cursor()
			datos = (int(demand.dayoftheweek),int(demand.shift),datetime.strptime(demand.at, '%Y-%m-%d'),)
			logging.info("Datos = " + str(datos))
			cursor.execute("SELECT * FROM fn_demandPK( %s, %s, %s)", datos)
			registros = cursor.fetchall()
			if (len(registros)>0):
				cursor.execute("SELECT * FROM fn_demandDel( %s, %s, %s)", datos)
				db.commit()
				registros = cursor.fetchall()
				logging.info("Eliminado ")
				respuesta+="OK;"
			else:
				logging.info("Registro no existe ")
				respuesta+="NOREC;"
		return {"estado": "OK", "mensaje": "Eliminados", "resultado": respuesta}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

async def deletedemandPK_DA(dayoftheweek: int,shift: int,at: str):
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(dayoftheweek),int(shift),datetime.strptime(at, '%Y-%m-%d'),)
		logging.info("Datos = " + str(datos))
		cursor.execute("SELECT * FROM fn_demandPK( %s, %s, %s)", datos)
		registros = cursor.fetchall()
		if (len(registros)>0):
			cursor.execute("SELECT * FROM fn_demandDelPK( %s, %s, %s)", datos)
			db.commit()
			registros = cursor.fetchall()
			logging.info("Eliminados ")
			return {"estado": "OK", "mensaje": "Eliminados", "resultado": None}
		else:
			logging.info("Registros no existen ")
			return {"estado": "NOREC", "mensaje": "Registros no existen", "resultado": None}
	except Exception as e:
		logging.info("Error " + str(e))
		return {"estado": "NOOK", "mensaje": str(e), "resultado": None }
	finally:
		cursor.close()
		db.close()

