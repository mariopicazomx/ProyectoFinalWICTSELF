class WictselfError(Exception):
    """Excepcion base para errores propios del dominio WICTSELF."""
    pass


class ConexionBDError(WictselfError):
    """Se lanza cuando falla la conexion a la base de datos."""
    pass


class HorarioNoDisponibleError(WictselfError):
    """Se lanza cuando se intenta agendar una cita fuera del horario
    del doctor o en un bloque de tiempo ya ocupado."""
    pass


class RegistroNoEncontradoError(WictselfError):
    """Se lanza cuando se busca un doctor, paciente o cita que no existe."""
    pass


class TransicionEstatusInvalidaError(WictselfError):
    """Se lanza cuando se intenta cambiar el estatus de una cita
    de forma no permitida (ej. de completada a pendiente)."""
    pass
