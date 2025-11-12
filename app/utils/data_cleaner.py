"""
Utilidades para limpieza y conversión de datos.
"""
import logging
from typing import Union

logger = logging.getLogger(__name__)


def clean_value(value: Union[str, float, int, None]) -> float:
    """
    Convierte un valor a float, manejando diferentes formatos numéricos.

    Args:
        value: Valor a convertir (puede ser string, float, int o None)

    Returns:
        float: Valor convertido a float, o 0.0 si no se pudo convertir

    Examples:
        >>> clean_value("123,45")
        123.45
        >>> clean_value("1.234.567")
        1234567.0
        >>> clean_value(None)
        0.0
    """
    if value is None:
        return 0.0

    try:
        string = str(value).strip()

        # Formato con coma decimal: "123,45" → "123.45"
        if ',' in string and '.' not in string:
            string = string.replace(',', '.')

        # Formato europeo con puntos de miles: "1.234.567" → "1234567"
        elif '.' in string:
            parts = string.split('.')
            if len(parts) > 1 and all(len(p) == 3 for p in parts[1:]):
                string = string.replace('.', '')

        return float(string)

    except (ValueError, TypeError) as e:
        logger.warning(
            f"No se pudo convertir el valor '{value}' a número. "
            f"Se usará 0.0. Error: {e}"
        )
        return 0.0
