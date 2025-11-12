"""
Punto de entrada principal de la aplicación.
"""
from flask import Flask

from app.config import Settings
from app.routes import graph_bp
from app.utils import setup_logger

# Configurar logging principal
logger = setup_logger('json-grafico', 'app.log')


def create_app() -> Flask:
    """
    Factory function para crear la aplicación Flask.

    Returns:
        Flask: Instancia de la aplicación configurada
    """
    app = Flask(__name__)

    # Configuración
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload
    app.config['JSON_AS_ASCII'] = False  # Soporte para UTF-8 en JSON

    # Inicializar directorios
    Settings.init_directories()

    # Registrar blueprints
    app.register_blueprint(graph_bp)

    logger.info("Aplicación Flask inicializada correctamente")
    logger.info(f"Directorio de gráficos: {Settings.GRAPH_DIR}")
    logger.info(f"Directorio de logs: {Settings.LOGS_DIR}")

    return app


if __name__ == "__main__":
    app = create_app()

    logger.info(
        f"Iniciando servidor en {Settings.FLASK_HOST}:{Settings.FLASK_PORT}"
    )
    logger.info(f"Debug mode: {Settings.FLASK_DEBUG}")

    app.run(
        host=Settings.FLASK_HOST,
        port=Settings.FLASK_PORT,
        debug=Settings.FLASK_DEBUG
    )
