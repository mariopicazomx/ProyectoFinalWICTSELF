import mysql.connector
from conexion_bd import obtener_conexion
from models.doctor import Doctor
from excepciones import RegistroNoEncontradoError


def crear(doctor: Doctor) -> int:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO doctor (nombre, especialidad, email) VALUES (%s, %s, %s)",
            (doctor.nombre, doctor.especialidad, doctor.email)
        )
        conexion.commit()
        return cursor.lastrowid
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()


def obtener_por_id(doctor_id: int) -> Doctor:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM doctor WHERE id = %s", (doctor_id,))
        fila = cursor.fetchone()
        if fila is None:
            raise RegistroNoEncontradoError(f"No existe un doctor con id {doctor_id}")
        return Doctor(id=fila["id"], nombre=fila["nombre"],
                       especialidad=fila["especialidad"], email=fila["email"])
    finally:
        conexion.close()


def listar() -> list[Doctor]:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM doctor")
        filas = cursor.fetchall()
        return [Doctor(id=f["id"], nombre=f["nombre"],
                        especialidad=f["especialidad"], email=f["email"]) for f in filas]
    finally:
        conexion.close()


def actualizar(doctor: Doctor) -> None:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE doctor SET nombre=%s, especialidad=%s, email=%s WHERE id=%s",
            (doctor.nombre, doctor.especialidad, doctor.email, doctor.id)
        )
        if cursor.rowcount == 0:
            raise RegistroNoEncontradoError(f"No existe un doctor con id {doctor.id}")
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()


def eliminar(doctor_id: int) -> None:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM doctor WHERE id = %s", (doctor_id,))
        if cursor.rowcount == 0:
            raise RegistroNoEncontradoError(f"No existe un doctor con id {doctor_id}")
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()
