from conexion_bd import obtener_conexion


def citas_por_especialidad() -> list[dict]:
    """Cuenta cuantas citas tiene cada especialidad (JOIN + GROUP BY)."""
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT d.especialidad, COUNT(c.id) AS total_citas
            FROM doctor d
            JOIN cita c ON c.doctor_id = d.id
            GROUP BY d.especialidad
            ORDER BY total_citas DESC
        """)
        return cursor.fetchall()
    finally:
        conexion.close()


def doctor_con_mas_citas_completadas() -> list[dict]:
    """Ranking de doctores por citas completadas (JOIN + GROUP BY + agregacion)."""
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT d.nombre, d.especialidad, COUNT(c.id) AS citas_completadas
            FROM doctor d
            JOIN cita c ON c.doctor_id = d.id
            WHERE c.estatus = 'completada'
            GROUP BY d.id, d.nombre, d.especialidad
            ORDER BY citas_completadas DESC
        """)
        return cursor.fetchall()
    finally:
        conexion.close()
