# Changelog

Todos los cambios notables de este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [2.0.0] - 2024-11-12

### Added
- Arquitectura modular completa con separación de responsabilidades
- Validación de datos con Pydantic
- Sistema de configuración con variables de entorno
- Logging profesional con rotación de archivos
- Tests unitarios completos con pytest
- Dockerfile y Docker Compose para deployment
- GitHub Actions para CI/CD
- Pre-commit hooks para calidad de código
- Type hints completos en toda la aplicación
- Documentación completa de API
- Health check endpoint
- Endpoint de documentación `/docs`

### Changed
- Reorganización completa del código en módulos
- Mejora en el manejo de errores
- Formato de números con € después del valor
- Optimización de generación de gráficos

### Fixed
- Problema con acceso a `total_vc` en datos raw
- Manejo de valores nulos y vacíos
- Posicionamiento de etiquetas en gráficos

## [1.0.0] - 2024-11-XX

### Added
- Versión inicial del generador de gráficos
- Soporte para VPE y VC
- Gráficos de barras y torta
- Top 10 VPE por medio
