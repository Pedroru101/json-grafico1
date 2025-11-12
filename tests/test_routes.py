"""
Tests para las rutas de la aplicación.
"""
import json
import pytest


class TestGraphRoutes:
    """Tests para los endpoints de gráficos."""

    def test_health_check(self, client):
        """Test del endpoint de health check."""
        response = client.get('/health')
        assert response.status_code == 200

        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'version' in data

    def test_api_docs(self, client):
        """Test del endpoint de documentación."""
        response = client.get('/docs')
        assert response.status_code == 200

        data = json.loads(response.data)
        assert 'endpoints' in data
        assert 'version' in data

    def test_generar_graficos_success(self, client, sample_data):
        """Test de generación exitosa de gráficos."""
        response = client.post(
            '/',
            data=json.dumps(sample_data),
            content_type='application/json'
        )

        assert response.status_code == 200

        data = json.loads(response.data)
        assert data['status'] == 'ok'
        assert 'archivos_generados' in data
        assert isinstance(data['archivos_generados'], list)

    def test_generar_graficos_empty_payload(self, client):
        """Test con payload vacío."""
        response = client.post(
            '/',
            data='',
            content_type='application/json'
        )

        assert response.status_code == 400

        data = json.loads(response.data)
        assert 'error' in data

    def test_generar_graficos_invalid_json(self, client):
        """Test con JSON inválido."""
        response = client.post(
            '/',
            data='invalid json',
            content_type='application/json'
        )

        assert response.status_code in [400, 415]

    def test_generar_graficos_list_format(self, client, sample_data):
        """Test con payload en formato lista."""
        response = client.post(
            '/',
            data=json.dumps([sample_data]),
            content_type='application/json'
        )

        assert response.status_code == 200

        data = json.loads(response.data)
        assert data['status'] == 'ok'

    def test_servir_grafico_not_found(self, client):
        """Test de servir gráfico que no existe."""
        response = client.get('/grafico/nonexistent.png')
        assert response.status_code == 404

        data = json.loads(response.data)
        assert 'error' in data
