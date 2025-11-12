"""
Tests para el servicio de gráficos.
"""
import pytest
from app.services import GraphService
from app.config import Settings


class TestGraphService:
    """Tests para GraphService."""

    def setup_method(self):
        """Setup para cada test."""
        self.service = GraphService()

    def test_generate_bar_chart_with_data(self):
        """Test de generación de gráfico de barras con datos válidos."""
        data = {'TV': 10000, 'Radio': 5000}
        result = self.service.generate_bar_chart(
            data,
            'Test Bar Chart',
            'test_bar.png'
        )

        assert result is not None
        assert 'test_bar.png' in result

    def test_generate_bar_chart_empty_data(self):
        """Test de generación de gráfico con datos vacíos."""
        result = self.service.generate_bar_chart(
            {},
            'Empty Chart',
            'empty.png'
        )

        assert result is None

    def test_generate_pie_chart_with_data(self):
        """Test de generación de gráfico de torta con datos válidos."""
        data = {'TV': 10000, 'Radio': 5000, 'Prensa': 3000}
        result = self.service.generate_pie_chart(
            data,
            'Test Pie Chart',
            'test_pie.png'
        )

        assert result is not None
        assert 'test_pie.png' in result

    def test_generate_top_vpe_chart_with_noticias(self):
        """Test de generación de gráfico Top VPE con noticias."""
        noticias = [
            {'titulo': 'Noticia 1', 'vpe': 5000},
            {'titulo': 'Noticia 2', 'vpe': 3000},
            {'titulo': 'Noticia 3', 'vpe': 7000}
        ]

        result = self.service.generate_top_vpe_chart(
            noticias,
            'TV'
        )

        assert result is not None
        assert 'top10_vpe_tv.png' in result

    def test_generate_top_vpe_chart_empty(self):
        """Test de generación de Top VPE sin noticias."""
        result = self.service.generate_top_vpe_chart(
            [],
            'TV'
        )

        assert result is None

    def test_process_media_data(self, sample_data):
        """Test de procesamiento completo de datos de medios."""
        result = self.service.process_media_data(
            sample_data,
            'http://localhost:10000'
        )

        assert isinstance(result, list)
        assert len(result) > 0
        assert all('http://localhost:10000' in url for url in result)


@pytest.fixture
def sample_data():
    """Datos de ejemplo para tests."""
    return {
        "TV": {"total_vpe": 10000},
        "TV_raw": {
            "noticias": [
                {"titulo": "Noticia TV 1", "vpe": 5000}
            ],
            "total_vc": 8000
        },
        "Radio": {"total_vpe": 5000},
        "Radio_raw": {
            "noticias": [],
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
