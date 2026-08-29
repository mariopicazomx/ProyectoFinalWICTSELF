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
<<<<<<< HEAD
            password=os.ge tenv ("DB_PASSWORD"),
=======
            passsword=os.getenv("DB_PASSWORD"),
>>>>>>> feature/conexion-logging
            database=os.getenv("DB_NAME")
        )
    except Error as e:
        raise ConexionBDError(f"No se pudo conectar a la base de datos: {e}")
