from src.models.standby import standbyModel,standbyPKModel,standbyNOPKModel
from src.dataaccess.llm import obtener_embeddings_openai_api
from src.dataaccess.connDB import conexion
from typing import List
from datetime import datetime
import psycopg2
import logging

async def addstandby_DA(standby: standbyModel, user: str):
	json_data={}
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d'),)
		cursor.execute("SELECT * FROM fn_standbyPK( %s, %s, %s)", datos)
		registros = cursor.fetchall()
		if (len(registros)==0):
			datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d') if standby.at else None,datetime.strptime(standby.to, '%Y-%m-%d') if standby.to else None,int(standby.seconds),int(standby.floor), user)
			logging.info("Datos = " + str(datos))
			cursor.execute("SELECT * FROM fn_standbyIns( %s, %s, %s, %s, %s, %s, %s)", datos)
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

async def updatestandby_DA(standby: standbyModel, user: str):
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d'),)
		cursor.execute("SELECT * FROM fn_standbyPK( %s, %s, %s)", datos)
		registros = cursor.fetchall()
		if (len(registros)>0):
			datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d') if standby.at else None,datetime.strptime(standby.to, '%Y-%m-%d') if standby.to else None,int(standby.seconds),int(standby.floor), user)
			logging.info("Datos = " + str(datos))
			cursor.execute("SELECT * FROM fn_standbyUpd( %s, %s, %s, %s, %s, %s, %s)", datos)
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

async def deletestandby_DA(dayoftheweek: int,shift: int,at: str):
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(dayoftheweek),int(shift),datetime.strptime(at, '%Y-%m-%d'),)
		logging.info("Datos = " + str(datos))
		cursor.execute("SELECT * FROM fn_standbyPK( %s, %s, %s)", datos)
		registros = cursor.fetchall()
		if (len(registros)>0):
			cursor.execute("SELECT * FROM fn_standbyDel( %s, %s, %s)", datos)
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

async def getstandbyPK_DA(dayoftheweek: int,shift: int,at: str):
	json_data={}
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (dayoftheweek,shift,at,)
		logging.info("Datos = " + str(datos))
		cursor.execute("SELECT * FROM fn_standbyPK( %s, %s, %s)", datos)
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

async def existstandby_DA(dayoftheweek: int,shift: int,at: str):
	json_data={}
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(dayoftheweek),int(shift),datetime.strptime(at, '%Y-%m-%d'),)
		logging.info("Datos = " + str(datos))
		cursor.execute("SELECT * FROM fn_standbyExist( %s, %s, %s)", datos)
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

async def getstandbySF_DA():
	json_data=[]
	try:
		db = conexion()
		cursor = db.cursor()
		cursor.execute("SELECT * FROM fn_standbySF()")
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

async def getstandbyNOPK_DA(standby: standbyNOPKModel):
	json_data=[]
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (datetime.strptime(standby.to, '%Y-%m-%d'),int(standby.seconds),int(standby.floor),)
		cursor.execute("SELECT * FROM fn_standbyNOPK( %s, %s, %s)", datos)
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

async def getstandbyT_DA(standby: standbyModel):
	json_data=[]
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d') if standby.at else None,datetime.strptime(standby.to, '%Y-%m-%d') if standby.to else None,int(standby.seconds),int(standby.floor),)
		cursor.execute("SELECT * FROM fn_standbyT( %s, %s, %s, %s, %s, %s)", datos)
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

async def existstandbyT_DA(standby: standbyModel):
	json_data={}
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d') if standby.at else None,datetime.strptime(standby.to, '%Y-%m-%d') if standby.to else None,int(standby.seconds),int(standby.floor))
		cursor.execute("SELECT * FROM fn_standbyExistT( %s, %s, %s, %s, %s, %s)", datos)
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

async def addstandbyBatch_DA(standbyList: List[standbyModel], user: str):
	try:
		db = conexion()
		respuesta: str
		respuesta=""
		for standby in standbyList:
			cursor = db.cursor()
			datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d'),)
			cursor.execute("SELECT * FROM fn_standbyPK( %s, %s, %s)", datos)
			registros = cursor.fetchall()
			if (len(registros)==0):
				datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d') if standby.at else None,datetime.strptime(standby.to, '%Y-%m-%d') if standby.to else None,int(standby.seconds),int(standby.floor), user)
				logging.info("Datos = " + str(datos))
				cursor.execute("SELECT * FROM fn_standbyIns( %s, %s, %s, %s, %s, %s, %s)", datos)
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

async def updatestandbyBatch_DA(standbyList: List[standbyModel], user: str):
	try:
		db = conexion()
		respuesta: str
		respuesta=""
		for standby in standbyList:
			cursor = db.cursor()
			datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d'),)
			cursor.execute("SELECT * FROM fn_standbyPK( %s, %s, %s)", datos)
			registros = cursor.fetchall()
			if (len(registros)>0):
				datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d') if standby.at else None,datetime.strptime(standby.to, '%Y-%m-%d') if standby.to else None,int(standby.seconds),int(standby.floor), user)
				logging.info("Datos = " + str(datos))
				cursor.execute("SELECT * FROM fn_standbyUpd( %s, %s, %s, %s, %s, %s, %s)", datos)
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

async def deletestandbyBatch_DA(standbyList: List[standbyPKModel]):
	try:
		respuesta: str
		respuesta=""
		db = conexion()
		for standby in standbyList:
			cursor = db.cursor()
			datos = (int(standby.dayoftheweek),int(standby.shift),datetime.strptime(standby.at, '%Y-%m-%d'),)
			logging.info("Datos = " + str(datos))
			cursor.execute("SELECT * FROM fn_standbyPK( %s, %s, %s)", datos)
			registros = cursor.fetchall()
			if (len(registros)>0):
				cursor.execute("SELECT * FROM fn_standbyDel( %s, %s, %s)", datos)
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

async def deletestandbyPK_DA(dayoftheweek: int,shift: int,at: str):
	try:
		db = conexion()
		cursor = db.cursor()
		datos = (int(dayoftheweek),int(shift),datetime.strptime(at, '%Y-%m-%d'),)
		logging.info("Datos = " + str(datos))
		cursor.execute("SELECT * FROM fn_standbyPK( %s, %s, %s)", datos)
		registros = cursor.fetchall()
		if (len(registros)>0):
			cursor.execute("SELECT * FROM fn_standbyDelPK( %s, %s, %s)", datos)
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

