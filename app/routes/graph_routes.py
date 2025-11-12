"""
Rutas para generación y servicio de gráficos.
"""
import os
from typing import Dict, Any
from flask import Blueprint, request, jsonify, send_file
from pydantic import ValidationError

from app.config import Settings
from app.services import GraphService
from app.models import GraphResponse
from app.utils import setup_logger

logger = setup_logger(__name__, 'graph_routes.log')

graph_bp = Blueprint('graphs', __name__)
graph_service = GraphService()


@graph_bp.route("/", methods=["POST"])
def generar_graficos():
    """
    Endpoint principal para generar gráficos.

    Acepta datos JSON con información de medios y noticias,
    y genera múltiples gráficos (barras, tortas, tops).

    Returns:
        JSON con status y lista de URLs de gráficos generados
    """
    try:
        payload = request.get_json()

        if not payload:
            logger.warning("Recibido cuerpo de solicitud vacío")
            return jsonify({
                "error": "El cuerpo de la solicitud está vacío o no es JSON válido"
            }), 400

        # Normalizar payload: aceptar lista o diccionario
        datos: Dict[str, Any] = {}

        if isinstance(payload, list) and payload:
            datos = payload[0]
            logger.info("Payload recibido como lista, procesando primer elemento")
        elif isinstance(payload, dict):
            datos = payload
            logger.info("Payload recibido como diccionario")
        else:
            logger.error(f"Formato de payload no válido: {type(payload)}")
            return jsonify({
                "error": "El formato del JSON no es ni un objeto ni una lista con un objeto"
            }), 400

        # Procesar datos y generar gráficos
        host_url = request.host_url.rstrip('/')
        graficos_generados = graph_service.process_media_data(datos, host_url)

        response = GraphResponse(
            status="ok",
            archivos_generados=graficos_generados
        )

        logger.info(
            f"Generados {len(graficos_generados)} gráficos exitosamente"
        )

        return jsonify(response.model_dump())

    except ValidationError as e:
        logger.error(f"Error de validación: {e}")
        return jsonify({
            "error": "Datos inválidos",
            "detalles": e.errors()
        }), 400

    except Exception as e:
        logger.error(f"Error inesperado: {str(e)}", exc_info=True)
        return jsonify({
            "error": f"Error interno del servidor: {str(e)}"
        }), 500


@graph_bp.route("/grafico/<nombre>")
def servir_grafico(nombre: str):
    """
    Endpoint para servir archivos de gráficos.

    Args:
        nombre: Nombre del archivo de gráfico

    Returns:
        Archivo PNG del gráfico o error 404
    """
    try:
        path = Settings.GRAPH_DIR / nombre

        if not path.exists():
            logger.warning(f"Gráfico no encontrado: {nombre}")
            return jsonify({"error": "Archivo no encontrado"}), 404

        logger.info(f"Sirviendo gráfico: {nombre}")
        return send_file(path, mimetype="image/png")

    except Exception as e:
        logger.error(f"Error al servir gráfico {nombre}: {str(e)}", exc_info=True)
        return jsonify({"error": "Error al servir el archivo"}), 500


@graph_bp.route("/health", methods=["GET"])
def health_check():
    """
    Endpoint de health check.

    Returns:
        JSON con status de la aplicación
    """
    return jsonify({
        "status": "healthy",
        "service": "json-grafico",
        "version": "2.0.0"
    })


@graph_bp.route("/docs", methods=["GET"])
def api_docs():
    """
    Endpoint con documentación básica de la API.

    Returns:
        JSON con información de los endpoints disponibles
    """
    return jsonify({
        "version": "2.0.0",
        "endpoints": {
            "POST /": {
                "description": "Genera gráficos a partir de datos JSON",
                "content_type": "application/json",
                "example_request": {
                    "TV": {"total_vpe": 10000},
                    "TV_raw": {
                        "noticias": [
                            {"titulo": "Noticia 1", "vpe": 5000}
                        ],
                        "total_vc": 8000
                    }
                }
            },
            "GET /grafico/<nombre>": {
                "description": "Obtiene un gráfico generado",
                "example": "/grafico/vpe_barra.png"
            },
            "GET /health": {
                "description": "Verifica el estado del servicio"
            },
            "GET /docs": {
                "description": "Muestra esta documentación"
            }
        }
    })
