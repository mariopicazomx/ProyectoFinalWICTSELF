import mysql.connector
from conexion_bd import obtener_conexion
from models.horario import HorarioDoctor


def crear(horario: HorarioDoctor) -> int:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO horario_doctor (doctor_id, dia_semana, hora_inicio, hora_fin) "
            "VALUES (%s, %s, %s, %s)",
            (horario.doctor_id, horario.dia_semana, horario.hora_inicio, horario.hora_fin)
        )
        conexion.commit()
        return cursor.lastrowid
    except mysql.connector.Error:
        conexion.rollback()
        raise
    finally:
        conexion.close()


def obtener_por_doctor_y_dia(doctor_id: int, dia_semana: str) -> list[HorarioDoctor]:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM horario_doctor WHERE doctor_id = %s AND dia_semana = %s",
            (doctor_id, dia_semana)
        )
        filas = cursor.fetchall()
        return [HorarioDoctor(id=f["id"], doctor_id=f["doctor_id"], dia_semana=f["dia_semana"],
                               hora_inicio=str(f["hora_inicio"]), hora_fin=str(f["hora_fin"])) for f in filas]
    finally:
        conexion.close()


def listar_por_doctor(doctor_id: int) -> list[HorarioDoctor]:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM horario_doctor WHERE doctor_id = %s", (doctor_id,))
        filas = cursor.fetchall()
        return [HorarioDoctor(id=f["id"], doctor_id=f["doctor_id"], dia_semana=f["dia_semana"],
                               hora_inicio=str(f["hora_inicio"]), hora_fin=str(f["hora_fin"])) for f in filas]
    finally:
        conexion.close()
