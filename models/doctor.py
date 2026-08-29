from dataclasses import dataclass
from typing import Optional


@dataclass
class Doctor:
    nombre: str
    especialidad: str
    email: str
    id: Optional[int] = None
