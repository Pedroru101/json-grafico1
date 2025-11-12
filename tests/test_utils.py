"""
Tests para utilidades.
"""
import pytest
from app.utils import clean_value


class TestDataCleaner:
    """Tests para funciones de limpieza de datos."""

    def test_clean_value_with_comma_decimal(self):
        """Test con formato de coma decimal."""
        assert clean_value("123,45") == 123.45
        assert clean_value("1.234,56") == pytest.approx(1234.56)

    def test_clean_value_with_dot_thousands(self):
        """Test con formato de punto de miles."""
        assert clean_value("1.234.567") == 1234567.0

    def test_clean_value_with_int(self):
        """Test con entero."""
        assert clean_value(1234) == 1234.0

    def test_clean_value_with_float(self):
        """Test con float."""
        assert clean_value(1234.56) == pytest.approx(1234.56)

    def test_clean_value_with_none(self):
        """Test con None."""
        assert clean_value(None) == 0.0

    def test_clean_value_with_invalid_string(self):
        """Test con string inválido."""
        assert clean_value("invalid") == 0.0
        assert clean_value("abc123") == 0.0

    def test_clean_value_with_empty_string(self):
        """Test con string vacío."""
        assert clean_value("") == 0.0
        assert clean_value("   ") == 0.0
