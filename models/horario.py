from dataclasses import dataclass
from typing import Optional


@dataclass
class HorarioDoctor:
    doctor_id: int
    dia_semana: str  
    hora_inicio: str  
    hora_fin: str     
    id: Optional[int] = None
