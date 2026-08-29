from datetime import date, time, datetime, timedelta
from models.cita import Cita, EstatusCita
from repositories import horario_repo, cita_repo
from excepciones import HorarioNoDisponibleError

DIAS_SEMANA = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]


def agendar_cita(doctor_id: int, paciente_id: int, fecha: date, hora_inicio: time) -> int:
    dia_semana = DIAS_SEMANA[fecha.weekday()]
    hora_fin = (datetime.combine(fecha, hora_inicio) + timedelta(hours=1)).time()

    bloques = horario_repo.obtener_por_doctor_y_dia(doctor_id, dia_semana)
    if not _dentro_de_algun_bloque(hora_inicio, hora_fin, bloques):
        raise HorarioNoDisponibleError(
            f"El doctor no atiende el {dia_semana} en el horario {hora_inicio}-{hora_fin}"
        )

    citas_existentes = cita_repo.obtener_por_doctor_y_fecha(doctor_id, fecha)
    if _existe_traslape(hora_inicio, hora_fin, citas_existentes):
        raise HorarioNoDisponibleError(
            f"El doctor ya tiene una cita el {fecha} de {hora_inicio} a {hora_fin}"
        )

    nueva_cita = Cita(
        doctor_id=doctor_id, paciente_id=paciente_id, fecha=fecha,
        hora_inicio=hora_inicio, hora_fin=hora_fin, estatus=EstatusCita.PENDIENTE
    )
    return cita_repo.crear(nueva_cita)


def _dentro_de_algun_bloque(hora_inicio: time, hora_fin: time, bloques: list) -> bool:
    for bloque in bloques:
        b_inicio = datetime.strptime(bloque.hora_inicio, "%H:%M:%S").time()
        b_fin = datetime.strptime(bloque.hora_fin, "%H:%M:%S").time()
        if hora_inicio >= b_inicio and hora_fin <= b_fin:
            return True
    return False


def _existe_traslape(hora_inicio: time, hora_fin: time, citas: list) -> bool:
    for cita in citas:
        if hora_inicio < cita.hora_fin and hora_fin > cita.hora_inicio:
            return True
    return False
