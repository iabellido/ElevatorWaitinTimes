import psycopg2
import configparser
import logging

def conexion():
	try:
		config = configparser.ConfigParser()
		config.read('conf/properties.ini')
		conn = psycopg2.connect(
			host=config.get("postgressql", "host"),
			user=config.get("postgressql", "user"),
			password=config.get("postgressql", "password"),
			dbname=config.get("postgressql", "database"),
			port=config.get("postgressql", "port")
		)
		return conn
	except Exception as e:
		logging.info("ERROR AL CONECTAR A POSTGRESQL " + str(e))
		return None
