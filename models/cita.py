from dataclasses import dataclass
from typing import Optional
from enum import Enum
from datetime import date, time


class EstatusCita(Enum):
    PENDIENTE = "pendiente"
    EN_CURSO = "en_curso"
    COMPLETADA = "completada"
    CANCELADA = "cancelada"


@dataclass
class Cita:
    doctor_id: int
    paciente_id: int
    fecha: date
    hora_inicio: time
    hora_fin: time
    estatus: EstatusCita = EstatusCita.PENDIENTE
    id: Optional[int] = None
