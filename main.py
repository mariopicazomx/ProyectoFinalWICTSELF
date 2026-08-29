from datetime import datetime
from models.doctor import Doctor
from models.paciente import Paciente
from models.cita import EstatusCita
from repositories import doctor_repo, paciente_repo, cita_repo, reporte_repo
from services import agenda_service, cita_service
from excepciones import (
    ConexionBDError, HorarioNoDisponibleError,
    RegistroNoEncontradoError, TransicionEstatusInvalidaError
)
import exportar


def menu_principal():
    while True:
        print("\n===== WICTSELF =====")
        print("1. Soy Doctor")
        print("2. Soy Paciente")
        print("3. Administrar catalogos (alta/baja de doctores y pacientes)")
        print("0. Salir")
        opcion = input("Elige una opcion: ")

        try:
            if opcion == "1":
                menu_doctor()
            elif opcion == "2":
                menu_paciente()
            elif opcion == "3":
                menu_administracion()
            elif opcion == "0":
                print("Hasta luego.")
                break
            else:
                print("Opcion no valida.")

        except ConexionBDError as e:
            print(f"[Error de conexion] {e}")
        except HorarioNoDisponibleError as e:
            print(f"[Horario no disponible] {e}")
        except TransicionEstatusInvalidaError as e:
            print(f"[Estatus invalido] {e}")
        except RegistroNoEncontradoError as e:
            print(f"[No encontrado] {e}")
        except ValueError as e:
            print(f"[Dato invalido] {e}")


# ---------- VISTA DOCTOR ----------

def menu_doctor():
    doctor_id = int(input("Tu ID de doctor: "))
    doctor_repo.obtener_por_id(doctor_id)  # valida que exista

    while True:
        print(f"\n--- Panel Doctor (id {doctor_id}) ---")
        print("1. Ver mi agenda")
        print("2. Cambiar estatus de una cita")
        print("3. Cancelar una cita")
        print("0. Regresar")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            ver_citas_doctor(doctor_id)
        elif opcion == "2":
            cambiar_estatus_cita()
        elif opcion == "3":
            cancelar_cita()
        elif opcion == "0":
            break
        else:
            print("Opcion no valida.")


def ver_citas_doctor(doctor_id: int):
    citas = cita_service.citas_del_doctor(doctor_id)
    if not citas:
        print("No tienes citas registradas.")
        return
    print(f"\n{'ID':<5}{'Fecha':<12}{'Hora':<15}{'Paciente':<10}{'Estatus':<12}")
    for cita in citas:
        rango_hora = f"{cita.hora_inicio}-{cita.hora_fin}"
        print(f"{cita.id:<5}{str(cita.fecha):<12}{rango_hora:<15}{cita.paciente_id:<10}{cita.estatus.value:<12}")


def cambiar_estatus_cita():
    cita_id = int(input("ID de la cita: "))
    estatus_actual_str = input("Estatus actual (pendiente/en_curso/completada/cancelada): ")
    nuevo_estatus_str = input("Nuevo estatus: ")

    estatus_actual = EstatusCita(estatus_actual_str)
    nuevo_estatus = EstatusCita(nuevo_estatus_str)

    cita_service.cambiar_estatus(cita_id, estatus_actual, nuevo_estatus)
    exportar.registrar_auditoria(cita_id, estatus_actual.value, nuevo_estatus.value)
    print("Estatus actualizado.")


def cancelar_cita():
    cita_id = int(input("ID de la cita a cancelar/eliminar: "))
    cita_service.eliminar_cita(cita_id)
    print("Cita eliminada.")


# ---------- VISTA PACIENTE ----------

def menu_paciente():
    while True:
        print("\n--- Panel Paciente ---")
        print("1. Ver doctores disponibles")
        print("2. Agendar cita")
        print("0. Regresar")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            ver_doctores()
        elif opcion == "2":
            agendar_cita()
        elif opcion == "0":
            break
        else:
            print("Opcion no valida.")


def ver_doctores():
    doctores = doctor_repo.listar()
    if not doctores:
        print("No hay doctores registrados.")
        return
    print(f"\n{'ID':<5}{'Nombre':<25}{'Especialidad':<20}")
    for doctor in doctores:
        print(f"{doctor.id:<5}{doctor.nombre:<25}{doctor.especialidad:<20}")


def agendar_cita():
    doctor_id = int(input("ID del doctor: "))
    paciente_id = int(input("Tu ID de paciente: "))
    fecha = datetime.strptime(input("Fecha (YYYY-MM-DD): "), "%Y-%m-%d").date()
    hora_inicio = datetime.strptime(input("Hora de inicio (HH:MM): "), "%H:%M").time()

    nueva_cita_id = agenda_service.agendar_cita(doctor_id, paciente_id, fecha, hora_inicio)
    print(f"Cita agendada con id {nueva_cita_id}")


# ---------- ADMINISTRACION (catalogos) ----------

def menu_administracion():
    while True:
        print("\n--- Administracion ---")
        print("1. Registrar doctor")
        print("2. Listar doctores")
        print("3. Actualizar doctor")
        print("4. Eliminar doctor")
        print("5. Registrar paciente")
        print("6. Listar pacientes")
        print("7. Actualizar paciente")
        print("8. Eliminar paciente")
        print("9. Exportar citas a CSV")
        print("10. Ver reporte: citas por especialidad")
        print("11. Ver reporte: ranking de doctores por citas completadas")
        print("0. Regresar")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            registrar_doctor()
        elif opcion == "2":
            ver_doctores()
        elif opcion == "3":
            actualizar_doctor()
        elif opcion == "4":
            eliminar_doctor()
        elif opcion == "5":
            registrar_paciente()
        elif opcion == "6":
            listar_pacientes()
        elif opcion == "7":
            actualizar_paciente()
        elif opcion == "8":
            eliminar_paciente()
        elif opcion == "9":
            exportar.exportar_citas_csv()
            print("Citas exportadas a reportes/citas.csv")
        elif opcion == "10":
            ver_reporte_especialidad()
        elif opcion == "11":
            ver_reporte_ranking()
        elif opcion == "0":
            break
        else:
            print("Opcion no valida.")


def registrar_doctor():
    nombre = input("Nombre del doctor: ")
    especialidad = input("Especialidad: ")
    email = input("Email: ")
    doctor = Doctor(nombre=nombre, especialidad=especialidad, email=email)
    nuevo_id = doctor_repo.crear(doctor)
    print(f"Doctor registrado con id {nuevo_id}")


def actualizar_doctor():
    doctor_id = int(input("ID del doctor a actualizar: "))
    doctor_actual = doctor_repo.obtener_por_id(doctor_id)
    print(f"Datos actuales: {doctor_actual}")
    nombre = input(f"Nuevo nombre [{doctor_actual.nombre}]: ") or doctor_actual.nombre
    especialidad = input(f"Nueva especialidad [{doctor_actual.especialidad}]: ") or doctor_actual.especialidad
    email = input(f"Nuevo email [{doctor_actual.email}]: ") or doctor_actual.email
    doctor_repo.actualizar(Doctor(id=doctor_id, nombre=nombre, especialidad=especialidad, email=email))
    print("Doctor actualizado.")


def eliminar_doctor():
    doctor_id = int(input("ID del doctor a eliminar: "))
    doctor_repo.eliminar(doctor_id)
    print("Doctor eliminado.")


def registrar_paciente():
    nombre = input("Nombre del paciente: ")
    edad = int(input("Edad: "))
    telefono = input("Telefono: ")
    paciente = Paciente(nombre=nombre, edad=edad, telefono=telefono)
    nuevo_id = paciente_repo.crear(paciente)
    print(f"Paciente registrado con id {nuevo_id}")


def listar_pacientes():
    pacientes = paciente_repo.listar()
    if not pacientes:
        print("No hay pacientes registrados.")
        return
    print(f"\n{'ID':<5}{'Nombre':<25}{'Edad':<6}{'Telefono':<15}")
    for p in pacientes:
        print(f"{p.id:<5}{p.nombre:<25}{p.edad:<6}{p.telefono:<15}")


def actualizar_paciente():
    paciente_id = int(input("ID del paciente a actualizar: "))
    actual = paciente_repo.obtener_por_id(paciente_id)
    print(f"Datos actuales: {actual}")
    nombre = input(f"Nuevo nombre [{actual.nombre}]: ") or actual.nombre
    edad_str = input(f"Nueva edad [{actual.edad}]: ")
    edad = int(edad_str) if edad_str else actual.edad
    telefono = input(f"Nuevo telefono [{actual.telefono}]: ") or actual.telefono
    paciente_repo.actualizar(Paciente(id=paciente_id, nombre=nombre, edad=edad, telefono=telefono))
    print("Paciente actualizado.")


def eliminar_paciente():
    paciente_id = int(input("ID del paciente a eliminar: "))
    paciente_repo.eliminar(paciente_id)
    print("Paciente eliminado.")


def ver_reporte_especialidad():
    datos = reporte_repo.citas_por_especialidad()
    if not datos:
        print("No hay datos suficientes para el reporte.")
        return
    print(f"\n{'Especialidad':<20}{'Total citas':<12}")
    for fila in datos:
        print(f"{fila['especialidad']:<20}{fila['total_citas']:<12}")


def ver_reporte_ranking():
    datos = reporte_repo.doctor_con_mas_citas_completadas()
    if not datos:
        print("No hay citas completadas todavia.")
        return
    print(f"\n{'Doctor':<25}{'Especialidad':<20}{'Completadas':<12}")
    for fila in datos:
        print(f"{fila['nombre']:<25}{fila['especialidad']:<20}{fila['citas_completadas']:<12}")


if __name__ == "__main__":
    menu_principal()
