# Guía de Contribución

Gracias por tu interés en contribuir a JSON Gráfico. Esta guía te ayudará a empezar.

## Código de Conducta

Este proyecto y todos los participantes están sujetos a un código de conducta. Al participar, se espera que respetes este código.

## Cómo Contribuir

### Reportar Bugs

Si encuentras un bug, por favor abre un issue con:

- Descripción clara del problema
- Pasos para reproducir
- Comportamiento esperado vs actual
- Versión de Python y dependencias
- Logs relevantes

### Proponer Features

Para proponer nuevas funcionalidades:

1. Abre un issue describiendo la feature
2. Explica el caso de uso
3. Discute la implementación propuesta

### Pull Requests

1. **Fork** el repositorio
2. **Crea una rama** desde `develop`:
   ```bash
   git checkout -b feature/mi-feature
   ```
3. **Implementa** tus cambios siguiendo los estándares del proyecto
4. **Añade tests** para tu código
5. **Ejecuta los tests**:
   ```bash
   pytest
   ```
6. **Ejecuta el linter**:
   ```bash
   black .
   flake8 .
   isort .
   ```
7. **Commit** tus cambios:
   ```bash
   git commit -m "Add: descripción del cambio"
   ```
8. **Push** a tu fork:
   ```bash
   git push origin feature/mi-feature
   ```
9. Abre un **Pull Request**

## Estándares de Código

### Python Style Guide

- Seguimos [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Formateamos con **Black** (line length: 100)
- Ordenamos imports con **isort**
- Validamos con **flake8**
- Type hints con **mypy**

### Docstrings

Usamos Google style docstrings:

```python
def funcion_ejemplo(param1: str, param2: int) -> bool:
    """
    Breve descripción de la función.

    Args:
        param1: Descripción del parámetro 1
        param2: Descripción del parámetro 2

    Returns:
        bool: Descripción del valor de retorno

    Raises:
        ValueError: Cuando ocurre X condición
    """
    pass
```

### Commits

Formato de mensajes de commit:

```
Tipo: Descripción corta

Descripción detallada opcional.
```

Tipos:
- `Add`: Nueva funcionalidad
- `Fix`: Corrección de bug
- `Update`: Actualización de funcionalidad existente
- `Refactor`: Refactorización de código
- `Docs`: Cambios en documentación
- `Test`: Añadir o actualizar tests
- `Chore`: Tareas de mantenimiento

## Testing

- Todos los PRs deben incluir tests
- Cobertura mínima: 80%
- Ejecutar tests antes de commit:
  ```bash
  pytest --cov=app --cov-report=html
  ```

## Pre-commit Hooks

Instala los hooks:

```bash
pre-commit install
```

Se ejecutarán automáticamente antes de cada commit.

## Desarrollo Local

```bash
# Clonar
git clone https://github.com/tu-usuario/json-grafico1.git
cd json-grafico1

# Entorno virtual
python -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements-dev.txt

# Instalar pre-commit
pre-commit install

# Ejecutar aplicación
python run.py
```

## Preguntas

Si tienes preguntas, abre un issue o contacta a los mantenedores.

---

¡Gracias por contribuir! 🎉
