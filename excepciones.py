# Excepciones personalizadas del sistema Software FJ

class SistemaError(Exception):
    pass

class ClienteInvalidoError(SistemaError):
    pass

class ServicioNoDisponibleError(SistemaError):
    pass

class ReservaInvalidaError(SistemaError):
    pass

class DuracionInvalidaError(SistemaError):
    pass
