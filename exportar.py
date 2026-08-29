import csv
import json
import os
from datetime import datetime
from repositories import cita_repo

CARPETA_REPORTES = "reportes"


def _asegurar_carpeta():
    os.makedirs(CARPETA_REPORTES, exist_ok=True)


def exportar_citas_csv(ruta: str = None) -> None:
    _asegurar_carpeta()
    ruta = ruta or os.path.join(CARPETA_REPORTES, "citas.csv")
    citas = cita_repo.listar_todas()
    with open(ruta, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["id", "doctor_id", "paciente_id", "fecha",
                            "hora_inicio", "hora_fin", "estatus"])
        for cita in citas:
            escritor.writerow([
                cita.id, cita.doctor_id, cita.paciente_id, cita.fecha,
                cita.hora_inicio, cita.hora_fin, cita.estatus.value
            ])


def registrar_auditoria(cita_id: int, estatus_anterior: str, estatus_nuevo: str,
                         ruta: str = None) -> None:
    _asegurar_carpeta()
    ruta = ruta or os.path.join(CARPETA_REPORTES, "auditoria.json")

    evento = {
        "cita_id": cita_id,
        "estatus_anterior": estatus_anterior,
        "estatus_nuevo": estatus_nuevo,
        "fecha_cambio": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    try:
        with open(ruta, mode="r", encoding="utf-8") as archivo:
            historial = json.load(archivo)
    except FileNotFoundError:
        historial = []

    historial.append(evento)

    with open(ruta, mode="w", encoding="utf-8") as archivo:
        json.dump(historial, archivo, indent=4, ensure_ascii=False)
