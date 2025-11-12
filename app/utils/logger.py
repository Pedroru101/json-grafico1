"""
Configuración de logging profesional con rotación de archivos.
"""
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Optional

from app.config import Settings


def setup_logger(
    name: str = __name__,
    log_file: Optional[str] = None,
    level: Optional[str] = None
) -> logging.Logger:
    """
    Configura y retorna un logger con handlers para consola y archivo.

    Args:
        name: Nombre del logger
        log_file: Ruta del archivo de log (opcional)
        level: Nivel de logging (opcional, usa settings por defecto)

    Returns:
        logging.Logger: Logger configurado
    """
    logger = logging.getLogger(name)

    # Evitar duplicación de handlers
    if logger.handlers:
        return logger

    log_level = getattr(logging, level or Settings.LOG_LEVEL)
    logger.setLevel(log_level)

    formatter = logging.Formatter(Settings.LOG_FORMAT)

    # Handler para consola
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Handler para archivo con rotación
    if log_file:
        Settings.LOGS_DIR.mkdir(parents=True, exist_ok=True)
        file_path = Settings.LOGS_DIR / log_file

        file_handler = RotatingFileHandler(
            file_path,
            maxBytes=Settings.LOG_MAX_BYTES,
            backupCount=Settings.LOG_BACKUP_COUNT,
            encoding='utf-8'
        )
        file_handler.setLevel(log_level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
