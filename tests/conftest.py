"""
Configuración de fixtures para pytest.
"""
import pytest
from run import create_app


@pytest.fixture
def app():
    """Fixture para crear la aplicación Flask."""
    app = create_app()
    app.config['TESTING'] = True
    yield app


@pytest.fixture
def client(app):
    """Fixture para el cliente de test."""
    return app.test_client()


@pytest.fixture
def sample_data():
    """Fixture con datos de ejemplo para tests."""
    return {
        "TV": {"total_vpe": 10000},
        "TV_raw": {
            "noticias": [
                {"titulo": "Noticia TV 1", "vpe": 5000},
                {"titulo": "Noticia TV 2", "vpe": 3000}
            ],
            "total_vc": 8000
        },
        "Radio": {"total_vpe": 5000},
        "Radio_raw": {
            "noticias": [
                {"titulo": "Noticia Radio 1", "vpe": 3000}
            ],
            "total_vc": 4000
        },
        "Prensa": {"total_vpe": 7000},
        "Prensa_raw": {
            "noticias": [],
            "total_vc": 6000
        },
        "Medios Digitales": {"total_vpe": 8000},
        "Medios Digitales_raw": {
            "noticias": [],
            "total_vc": 7000
        }
    }
