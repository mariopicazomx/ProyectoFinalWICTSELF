import mysql.connector
from conexion_bd import obtener_conexion
from models.paciente import Paciente
from excepciones import RegistroNoEncontradoError


def crear(paciente: Paciente) -> int:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO paciente (nombre, edad, telefono) VALUES (%s, %s, %s)",
            (paciente.nombre, paciente.edad, paciente.telefono)
        )
        conexion.commit()
        return cursor.lastrowid
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()


def obtener_por_id(paciente_id: int) -> Paciente:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM paciente WHERE id = %s", (paciente_id,))
        fila = cursor.fetchone()
        if fila is None:
            raise RegistroNoEncontradoError(f"No existe un paciente con id {paciente_id}")
        return Paciente(id=fila["id"], nombre=fila["nombre"],
                         edad=fila["edad"], telefono=fila["telefono"])
    finally:
        conexion.close()


def listar() -> list[Paciente]:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM paciente")
        filas = cursor.fetchall()
        return [Paciente(id=f["id"], nombre=f["nombre"],
                          edad=f["edad"], telefono=f["telefono"]) for f in filas]
    finally:
        conexion.close()


def actualizar(paciente: Paciente) -> None:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE paciente SET nombre=%s, edad=%s, telefono=%s WHERE id=%s",
            (paciente.nombre, paciente.edad, paciente.telefono, paciente.id)
        )
        if cursor.rowcount == 0:
            raise RegistroNoEncontradoError(f"No existe un paciente con id {paciente.id}")
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()


def eliminar(paciente_id: int) -> None:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM paciente WHERE id = %s", (paciente_id,))
        if cursor.rowcount == 0:
            raise RegistroNoEncontradoError(f"No existe un paciente con id {paciente_id}")
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()
