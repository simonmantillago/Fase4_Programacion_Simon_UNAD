# modelos.py
# Clases del sistema Software FJ

from abc import ABC, abstractmethod
from excepciones import ClienteInvalidoError, ServicioNoDisponibleError, ReservaInvalidaError, DuracionInvalidaError
from logger import registrar_error, registrar_evento


# Clase abstracta base
class Entidad(ABC):

    def __init__(self, id, nombre):
        self._id = id
        self._nombre = nombre

    @property
    def id(self):
        return self._id

    @property
    def nombre(self):
        return self._nombre

    @abstractmethod
    def describir(self):
        pass

    def __str__(self):
        return self.describir()


# Cliente con encapsulacion y validaciones
class Cliente(Entidad):

    def __init__(self, id, nombre, email, telefono):
        if not nombre or not nombre.strip():
            raise ClienteInvalidoError("El nombre no puede estar vacio.")
        if "@" not in email or "." not in email:
            raise ClienteInvalidoError(f"El email '{email}' no es valido.")
        if not telefono.isdigit():
            raise ClienteInvalidoError(f"El telefono '{telefono}' solo debe contener numeros.")

        super().__init__(id, nombre.strip())
        self.__email = email
        self.__telefono = telefono

    @property
    def email(self):
        return self.__email

    @property
    def telefono(self):
        return self.__telefono

    def describir(self):
        return f"Cliente #{self._id} | {self._nombre} | {self.__email} | Tel: {self.__telefono}"


# Clase abstracta para los servicios
class Servicio(Entidad):

    def __init__(self, id, nombre, precio_base, disponible=True):
        if precio_base <= 0:
            raise ServicioNoDisponibleError("El precio base debe ser mayor a cero.")
        super().__init__(id, nombre)
        self._precio_base = precio_base
        self._disponible = disponible

    @abstractmethod
    def calcular_costo(self, duracion, aplicar_impuesto=False, descuento=0.0):
        pass

    @abstractmethod
    def validar_parametros(self, duracion):
        pass

    def describir(self):
        estado = "Disponible" if self._disponible else "No disponible"
        return f"Servicio #{self._id} | {self._nombre} | ${self._precio_base:.2f} | {estado}"


# Reserva de sala - cobra por hora
class ReservaSala(Servicio):

    def __init__(self, id, capacidad, disponible=True):
        super().__init__(id, "Reserva de Sala", 50000.0, disponible)
        if capacidad <= 0:
            raise ServicioNoDisponibleError("La capacidad debe ser mayor a cero.")
        self._capacidad = capacidad

    def validar_parametros(self, duracion):
        if duracion <= 0:
            raise DuracionInvalidaError("La duracion debe ser mayor a cero.")
        if not self._disponible:
            raise ServicioNoDisponibleError("La sala no esta disponible.")

    def calcular_costo(self, duracion, aplicar_impuesto=False, descuento=0.0):
        self.validar_parametros(duracion)
        costo = self._precio_base * duracion
        costo = costo - (costo * descuento)
        if aplicar_impuesto:
            costo = costo * 1.19
        return round(costo, 2)

    def describir(self):
        return f"{super().describir()} | Capacidad: {self._capacidad} personas | ${self._precio_base:.2f}/hora"


# Alquiler de equipo - cobra por dia
class AlquilerEquipo(Servicio):

    def __init__(self, id, tipo_equipo, disponible=True):
        super().__init__(id, "Alquiler de Equipo", 80000.0, disponible)
        if not tipo_equipo or not tipo_equipo.strip():
            raise ServicioNoDisponibleError("El tipo de equipo no puede estar vacio.")
        self._tipo_equipo = tipo_equipo.strip()

    def validar_parametros(self, duracion):
        if duracion <= 0:
            raise DuracionInvalidaError("La duracion debe ser mayor a cero.")
        if not self._disponible:
            raise ServicioNoDisponibleError(f"El equipo '{self._tipo_equipo}' no esta disponible.")

    def calcular_costo(self, duracion, aplicar_impuesto=False, descuento=0.0):
        self.validar_parametros(duracion)
        costo = self._precio_base * duracion
        costo = costo - (costo * descuento)
        if aplicar_impuesto:
            costo = costo * 1.19
        return round(costo, 2)

    def describir(self):
        return f"{super().describir()} | Equipo: {self._tipo_equipo} | ${self._precio_base:.2f}/dia"


# Asesoria corporativa - cobra por sesion
class AsesoriaCorporativa(Servicio):

    especialidades = ["tecnologia", "finanzas", "legal", "marketing"]

    def __init__(self, id, especialidad, disponible=True):
        super().__init__(id, "Asesoria Corporativa", 150000.0, disponible)
        if especialidad.lower() not in self.especialidades:
            raise ServicioNoDisponibleError(
                f"Especialidad '{especialidad}' no valida. Opciones: {self.especialidades}"
            )
        self._especialidad = especialidad.lower()

    def validar_parametros(self, duracion):
        if duracion <= 0:
            raise DuracionInvalidaError("El numero de sesiones debe ser mayor a cero.")
        if not self._disponible:
            raise ServicioNoDisponibleError(f"La asesoria de '{self._especialidad}' no esta disponible.")

    def calcular_costo(self, duracion, aplicar_impuesto=False, descuento=0.0):
        self.validar_parametros(duracion)
        costo = self._precio_base * duracion
        costo = costo - (costo * descuento)
        if aplicar_impuesto:
            costo = costo * 1.19
        return round(costo, 2)

    def describir(self):
        return f"{super().describir()} | Especialidad: {self._especialidad} | ${self._precio_base:.2f}/sesion"


# Reserva que une cliente, servicio y duracion
class Reserva:

    _contador = 1

    def __init__(self, cliente, servicio, duracion):
        self._id = Reserva._contador
        Reserva._contador += 1
        self._cliente = cliente
        self._servicio = servicio
        self._duracion = duracion
        self._estado = "pendiente"
        self._costo_total = 0.0

    def confirmar(self, aplicar_impuesto=False, descuento=0.0):
        try:
            self._servicio.validar_parametros(self._duracion)
            costo = self._servicio.calcular_costo(self._duracion, aplicar_impuesto, descuento)

        except (DuracionInvalidaError, ServicioNoDisponibleError) as e:
            registrar_error(f"Reserva #{self._id} fallida: {e}")
            raise ReservaInvalidaError(f"No se pudo confirmar la reserva #{self._id}.") from e

        else:
            self._costo_total = costo
            self._estado = "confirmada"
            print(f"Reserva #{self._id} confirmada. Costo total: ${costo:.2f}")

        finally:
            print(f"Intento de confirmacion de reserva #{self._id} procesado.")

    def cancelar(self):
        try:
            if self._estado == "cancelada":
                raise ReservaInvalidaError(f"La reserva #{self._id} ya estaba cancelada.")
        except ReservaInvalidaError as e:
            registrar_error(str(e))
            print(f"Error: {e}")
        else:
            self._estado = "cancelada"
            print(f"Reserva #{self._id} cancelada correctamente.")

    def __str__(self):
        return (
            f"Reserva #{self._id} | Cliente: {self._cliente.nombre} | "
            f"Servicio: {self._servicio.nombre} | Duracion: {self._duracion} | "
            f"Estado: {self._estado} | Costo: ${self._costo_total:.2f}"
        )