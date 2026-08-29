# WICTSELF — Sistema de Citas Médicas

Sistema backend para gestionar citas médicas entre pacientes y doctores. Cada doctor
tiene un horario propio; los pacientes agendan citas dentro de esos horarios y el
sistema valida disponibilidad automáticamente. Los doctores pueden consultar su
agenda y actualizar el estatus de cada cita (pendiente, en curso, completada,
cancelada).

## Características

- Arquitectura en capas: `models/`, `repositories/`, `services/`, `main.py`.
- Persistencia en MySQL con relaciones 1:N (doctor → horarios, doctor → citas,
  paciente → citas).
- CRUD completo sobre doctores, pacientes y citas.
- Validación de disponibilidad antes de agendar (horario del doctor + traslapes).
- Máquina de estados para el cambio de estatus de una cita.
- Exportación de citas a CSV y auditoría de cambios de estatus en JSON.
- Reportes con JOIN y GROUP BY (citas por especialidad, ranking de doctores).
- Manejo de errores con excepciones propias del dominio.
- Credenciales de base de datos gestionadas por variables de entorno (`.env`).

## Requisitos

- Python 3.10+
- MySQL Server 8+
- Librerías `mysql-connector-python` y `python-dotenv`

## Instalación

1. Clona el repositorio:
   ```
   git clone <url-del-repo>
   cd WICTSELF
   ```

2. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```

3. Crea la base de datos ejecutando el script SQL:
   ```
   mysql -u root -p < BaseDeDatos/wictself.sql
   ```

4. Copia `.env.example` a `.env` y ajusta tus credenciales:
   ```
   cp .env.example .env
   ```

## Cómo correrlo

Desde la raíz del proyecto:

```
python main.py
```

Aparecerá un menú de consola con tres entradas: Doctor, Paciente y Administración.
Desde ahí puedes registrar doctores/pacientes, agendar citas, cambiar su estatus,
consultar la agenda de un doctor, ver reportes y exportar el reporte de citas a CSV.

## Estructura del proyecto

```
WICTSELF/
├── models/
├── repositories/
├── services/
├── BaseDeDatos/
│   └── wictself.sql
├── reportes/
├── excepciones.py
├── conexion_bd.py
├── exportar.py
├── main.py
├── .env.example
├── requirements.txt
├── .gitignore
├── CONFLICTOS.md
└── README.md
```

## Autor

Mario — Proyecto final, curso Python-Middle-ALEE.
