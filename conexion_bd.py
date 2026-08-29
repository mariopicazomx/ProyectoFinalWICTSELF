import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
from excepciones import ConexionBDError

load_dotenv()


def obtener_conexion():
    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.ge tenv ("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
    except Error as e:
        raise ConexionBDError(f"No se pudo conectar a la base de datos: {e}")
