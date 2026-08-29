from dataclasses import dataclass
from typing import Optional


@dataclass
class Paciente:
    nombre: str
    edad: int
    telefono: str
    id: Optional[int] = None
