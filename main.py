import os
from modelos import Cliente, ReservaSala, AlquilerEquipo, AsesoriaCorporativa, Reserva
from excepciones import ClienteInvalidoError, ServicioNoDisponibleError, ReservaInvalidaError
from logger import registrar_error, registrar_evento

# Listas para guardar los datos en memoria
clientes = []
servicios = []
reservas = []


def limpiar():
    os.system("cls" if os.name == "nt" else "clear")


def mostrar_menu():
    limpiar()
    print("========== SISTEMA SOFTWARE FJ ==========")
    print("1. Registrar cliente")
    print("2. Ver clientes")
    print("3. Crear servicio")
    print("4. Ver servicios")
    print("5. Hacer una reserva")
    print("6. Cancelar una reserva")
    print("7. Ver reservas")
    print("0. Salir")
    print("=========================================")


def pedir_texto(mensaje):
    # Pide un texto hasta que no este vacio
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede estar vacio. Intentalo de nuevo.")


def pedir_entero(mensaje):
    # Pide un numero entero hasta que sea valido
    while True:
        try:
            valor = int(input(mensaje).strip())
            return valor
        except ValueError:
            print("Debes ingresar un numero entero. Intentalo de nuevo.")


def pedir_flotante(mensaje):
    # Pide un numero decimal hasta que sea valido y mayor a cero
    while True:
        try:
            valor = float(input(mensaje).strip())
            if valor <= 0:
                print("El valor debe ser mayor a cero. Intentalo de nuevo.")
            else:
                return valor
        except ValueError:
            print("Debes ingresar un numero valido. Intentalo de nuevo.")


def pedir_descuento(mensaje):
    # Pide un descuento entre 0 y 0.99
    while True:
        try:
            entrada = input(mensaje).strip()
            valor = float(entrada) if entrada else 0.0
            if 0.0 <= valor < 1.0:
                return valor
            print("El descuento debe estar entre 0 y 0.99. Intentalo de nuevo.")
        except ValueError:
            print("Ingresa un valor decimal valido, ej: 0.10 para 10%.")


def pedir_sino(mensaje):
    # Pide s o n hasta que sea una de las dos
    while True:
        valor = input(mensaje).strip().lower()
        if valor in ("s", "n"):
            return valor == "s"
        print("Responde con 's' o 'n'.")


def registrar_cliente():
    limpiar()
    print("-- Registrar cliente --\n")

    nombre = pedir_texto("Nombre: ")

    # Email: hasta que sea valido
    while True:
        email = pedir_texto("Email: ")
        try:
            Cliente(0, nombre, email, "0000000000")
            break
        except ClienteInvalidoError as e:
            registrar_error(f"Email invalido ingresado: {e}")
            print(f"Error: {e} Intentalo de nuevo.")

    # Telefono: hasta que sea valido
    while True:
        telefono = pedir_texto("Telefono: ")
        try:
            cliente = Cliente(len(clientes) + 1, nombre, email, telefono)
            break
        except ClienteInvalidoError as e:
            registrar_error(f"Telefono invalido ingresado: {e}")
            print(f"Error: {e} Intentalo de nuevo.")

    clientes.append(cliente)
    registrar_evento(f"[CLIENTE REGISTRADO] ID:{cliente.id} | Nombre:{cliente.nombre} | Email:{cliente.email}")
    print(f"\nCliente '{cliente.nombre}' registrado correctamente.")
    input("\nPresiona Enter para volver al menu...")


def ver_clientes():
    limpiar()
    print("-- Clientes registrados --\n")
    if not clientes:
        print("No hay clientes registrados.")
    else:
        for c in clientes:
            print(c)
    input("\nPresiona Enter para volver al menu...")


def crear_servicio():
    limpiar()
    print("-- Crear servicio --\n")
    print("1. Reserva de sala")
    print("2. Alquiler de equipo")
    print("3. Asesoria corporativa")

    # Tipo: hasta que sea 1, 2 o 3
    while True:
        tipo = pedir_texto("\nTipo de servicio (1/2/3): ")
        if tipo in ("1", "2", "3"):
            break
        print("Opcion no valida. Ingresa 1, 2 o 3.")

    id_servicio = len(servicios) + 1

    if tipo == "1":
        while True:
            try:
                capacidad = pedir_entero("Capacidad de la sala (personas): ")
                servicio = ReservaSala(id_servicio, capacidad=capacidad)
                break
            except ServicioNoDisponibleError as e:
                registrar_error(f"Servicio invalido: {e}")
                print(f"Error: {e} Intentalo de nuevo.")

    elif tipo == "2":
        while True:
            try:
                tipo_equipo = pedir_texto("Tipo de equipo: ")
                servicio = AlquilerEquipo(id_servicio, tipo_equipo=tipo_equipo)
                break
            except ServicioNoDisponibleError as e:
                registrar_error(f"Servicio invalido: {e}")
                print(f"Error: {e} Intentalo de nuevo.")

    elif tipo == "3":
        print("Especialidades: tecnologia, finanzas, legal, marketing")
        while True:
            try:
                especialidad = pedir_texto("Especialidad: ")
                servicio = AsesoriaCorporativa(id_servicio, especialidad=especialidad)
                break
            except ServicioNoDisponibleError as e:
                registrar_error(f"Especialidad invalida ingresada '{especialidad}': {e}")
                print(f"Error: {e} Intentalo de nuevo.")

    servicios.append(servicio)
    registrar_evento(f"[SERVICIO CREADO] ID:{servicio.id} | Tipo:{servicio.nombre}")
    print(f"\nServicio creado: {servicio}")
    input("\nPresiona Enter para volver al menu...")


def ver_servicios():
    limpiar()
    print("-- Servicios disponibles --\n")
    if not servicios:
        print("No hay servicios creados.")
    else:
        for s in servicios:
            print(s)
    input("\nPresiona Enter para volver al menu...")


def hacer_reserva():
    limpiar()
    print("-- Hacer reserva --\n")

    if not clientes:
        print("No hay clientes. Registra uno primero.")
        input("\nPresiona Enter para volver al menu...")
        return
    if not servicios:
        print("No hay servicios. Crea uno primero.")
        input("\nPresiona Enter para volver al menu...")
        return

    # Seleccionar cliente
    print("Clientes:")
    for c in clientes:
        print(f"  [{c.id}] {c.nombre}")

    while True:
        id_cliente = pedir_entero("\nID del cliente: ")
        cliente = next((c for c in clientes if c.id == id_cliente), None)   
        if cliente:
            break
        print("Cliente no encontrado. Intenta con otro ID.")

    # Seleccionar servicio
    print("\nServicios:")
    for s in servicios:
        print(f"  [{s.id}] {s.nombre}")

    while True:
        id_servicio = pedir_entero("\nID del servicio: ")
        servicio = next((s for s in servicios if s.id == id_servicio), None)
        if servicio:
            break
        print("Servicio no encontrado. Intenta con otro ID.")

    # Duracion, IVA y descuento hasta que la reserva sea valida
    while True:
        try:
            duracion = pedir_flotante("\nDuracion (horas/dias/sesiones): ")
            aplicar_iva = pedir_sino("Aplicar IVA 19%? (s/n): ")
            descuento = pedir_descuento("Descuento (ej: 0.10 para 10%, Enter para ninguno): ")

            reserva = Reserva(cliente, servicio, duracion)
            reserva.confirmar(aplicar_impuesto=aplicar_iva, descuento=descuento)
            reservas.append(reserva)
            registrar_evento(
                f"[RESERVA CONFIRMADA] ID:{reserva._id} | Cliente:{cliente.nombre} | "
                f"Servicio:{servicio.nombre} | Duracion:{duracion} | IVA:{aplicar_iva} | "
                f"Descuento:{descuento} | Total:${reserva._costo_total:.2f}"
            )
            break
        except ReservaInvalidaError as e:
            registrar_error(f"[RESERVA FALLIDA] Cliente:{cliente.nombre} | Servicio:{servicio.nombre} | Error:{e}")
            print(f"Error: {e} Intentalo de nuevo.")

    input("\nPresiona Enter para volver al menu...")


def cancelar_reserva():
    limpiar()
    print("-- Cancelar reserva --\n")

    if not reservas:
        print("No hay reservas registradas.")
        input("\nPresiona Enter para volver al menu...")
        return

    for r in reservas:
        print(r)

    while True:
        id_reserva = pedir_entero("\nID de la reserva a cancelar: ")
        reserva = next((r for r in reservas if r._id == id_reserva), None)
        if reserva:
            break
        print("Reserva no encontrada. Intenta con otro ID.")

    reserva.cancelar()
    registrar_evento(f"[RESERVA CANCELADA] ID:{reserva._id} | Cliente:{reserva._cliente.nombre}")
    input("\nPresiona Enter para volver al menu...")


def ver_reservas():
    limpiar()
    print("-- Reservas del sistema --\n")
    if not reservas:
        print("No hay reservas registradas.")
    else:
        for r in reservas:
            print(r)
    input("\nPresiona Enter para volver al menu...")


if __name__ == "__main__":
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opcion: ").strip()

        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            ver_clientes()
        elif opcion == "3":
            crear_servicio()
        elif opcion == "4":
            ver_servicios()
        elif opcion == "5":
            hacer_reserva()
        elif opcion == "6":
            cancelar_reserva()
        elif opcion == "7":
            ver_reservas()
        elif opcion == "0":
            print("Hasta luego.")
            break
        else:
            print("Opcion no valida.")
            input("\nPresiona Enter para volver al menu...")