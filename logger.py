# Módulo encargado de registrar errores y eventos en el archivo de logs

import logging

# Configuración del archivo de logs
logging.basicConfig(
    filename="eventos.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def registrar_error(mensaje: str):
    """Registra un error en el archivo de logs."""
    logging.error(mensaje)


def registrar_evento(mensaje: str):
    """Registra un evento informativo en el archivo de logs."""
    logging.info(mensaje)
