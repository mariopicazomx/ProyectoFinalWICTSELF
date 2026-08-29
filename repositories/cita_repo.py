import mysql.connector
from datetime import date
from conexion_bd import obtener_conexion
from models.cita import Cita, EstatusCita
from excepciones import RegistroNoEncontradoError


def crear(cita: Cita) -> int:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO cita (doctor_id, paciente_id, fecha, hora_inicio, hora_fin, estatus) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (cita.doctor_id, cita.paciente_id, cita.fecha,
             cita.hora_inicio, cita.hora_fin, cita.estatus.value)
        )
        conexion.commit()
        return cursor.lastrowid
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()


def obtener_por_doctor_y_fecha(doctor_id: int, fecha: date) -> list[Cita]:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM cita WHERE doctor_id = %s AND fecha = %s AND estatus != %s",
            (doctor_id, fecha, EstatusCita.CANCELADA.value)
        )
        filas = cursor.fetchall()
        return [_fila_a_cita(f) for f in filas]
    finally:
        conexion.close()


def listar_por_doctor(doctor_id: int) -> list[Cita]:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM cita WHERE doctor_id = %s ORDER BY fecha, hora_inicio", (doctor_id,))
        filas = cursor.fetchall()
        return [_fila_a_cita(f) for f in filas]
    finally:
        conexion.close()


def listar_todas() -> list[Cita]:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM cita ORDER BY fecha, hora_inicio")
        filas = cursor.fetchall()
        return [_fila_a_cita(f) for f in filas]
    finally:
        conexion.close()


def actualizar_estatus(cita_id: int, nuevo_estatus: EstatusCita) -> None:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE cita SET estatus = %s WHERE id = %s",
            (nuevo_estatus.value, cita_id)
        )
        if cursor.rowcount == 0:
            raise RegistroNoEncontradoError(f"No existe una cita con id {cita_id}")
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()


def eliminar(cita_id: int) -> None:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM cita WHERE id = %s", (cita_id,))
        if cursor.rowcount == 0:
            raise RegistroNoEncontradoError(f"No existe una cita con id {cita_id}")
        conexion.commit()
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()


def _fila_a_cita(f: dict) -> Cita:
    return Cita(
        id=f["id"], doctor_id=f["doctor_id"], paciente_id=f["paciente_id"],
        fecha=f["fecha"], hora_inicio=f["hora_inicio"], hora_fin=f["hora_fin"],
        estatus=EstatusCita(f["estatus"])
    )
