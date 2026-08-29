from models.cita import EstatusCita
from repositories import cita_repo
from excepciones import TransicionEstatusInvalidaError

TRANSICIONES_VALIDAS = {
    EstatusCita.PENDIENTE: {EstatusCita.EN_CURSO, EstatusCita.CANCELADA},
    EstatusCita.EN_CURSO: {EstatusCita.COMPLETADA, EstatusCita.CANCELADA},
    EstatusCita.COMPLETADA: set(),
    EstatusCita.CANCELADA: set(),
}


def cambiar_estatus(cita_id: int, estatus_actual: EstatusCita, nuevo_estatus: EstatusCita) -> None:
    if nuevo_estatus not in TRANSICIONES_VALIDAS[estatus_actual]:
        raise TransicionEstatusInvalidaError(
            f"No se puede pasar una cita de '{estatus_actual.value}' a '{nuevo_estatus.value}'"
        )
    cita_repo.actualizar_estatus(cita_id, nuevo_estatus)


def citas_del_doctor(doctor_id: int) -> list:
    return cita_repo.listar_por_doctor(doctor_id)


def eliminar_cita(cita_id: int) -> None:
    cita_repo.eliminar(cita_id)
