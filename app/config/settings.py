"""
Configuración de la aplicación.
"""
import os
from pathlib import Path
from typing import List

class Settings:
    """Configuración centralizada de la aplicación."""

    # Directorios
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    GRAPH_DIR: Path = BASE_DIR / "graficos"
    LOGS_DIR: Path = BASE_DIR / "logs"

    # Flask
    FLASK_HOST: str = os.getenv("FLASK_HOST", "0.0.0.0")
    FLASK_PORT: int = int(os.getenv("FLASK_PORT", "10000"))
    FLASK_DEBUG: bool = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    # Gráficos
    GRAPH_DPI: int = int(os.getenv("GRAPH_DPI", "300"))
    PALETTE: List[str] = [
        '#4285F4',  # Google Blue
        '#EA4335',  # Google Red
        '#34A853',  # Google Green
        '#FBBC05',  # Google Yellow
        '#FF6D00',  # Deep Orange
        '#673AB7'   # Deep Purple
    ]

    # Medios de comunicación
    MEDIOS: List[str] = [
        'Medios Digitales',
        'Prensa',
        'Radio',
        'TV'
    ]

    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_MAX_BYTES: int = 10 * 1024 * 1024  # 10MB
    LOG_BACKUP_COUNT: int = 5

    @classmethod
    def init_directories(cls) -> None:
        """Crea los directorios necesarios si no existen."""
        cls.GRAPH_DIR.mkdir(parents=True, exist_ok=True)
        cls.LOGS_DIR.mkdir(parents=True, exist_ok=True)

settings = Settings()
