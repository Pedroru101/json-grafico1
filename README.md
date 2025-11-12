# 📊 JSON Gráfico - Generador de Gráficos de Medios

![Python Version](https://img.shields.io/badge/python-3.9+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

Aplicación profesional Flask para generar gráficos estadísticos a partir de datos de medios de comunicación en formato JSON. Genera automáticamente gráficos de barras, tortas y rankings de noticias por VPE (Valor Publicitario Equivalente).

## ✨ Características

- 🎨 **Múltiples tipos de gráficos**: Barras, tortas y rankings horizontales
- 📱 **API RESTful** con validación de datos usando Pydantic
- 🔧 **Arquitectura modular** con separación de responsabilidades
- 📝 **Logging profesional** con rotación de archivos
- 🐳 **Docker ready** con Docker Compose
- ✅ **Type hints completos** para mejor mantenibilidad
- 🧪 **Tests unitarios** incluidos
- 📊 **Gráficos de alta calidad** (300 DPI)

## 🚀 Instalación

### Instalación Local

```bash
# Clonar e instalar
git clone https://github.com/tu-usuario/json-grafico1.git
cd json-grafico1
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Ejecutar
python run.py
```

### Instalación con Docker

```bash
docker-compose up -d
```

## 📖 Uso

### Generar Gráficos

**POST** `/`

```bash
curl -X POST http://localhost:10000/ \
  -H "Content-Type: application/json" \
  -d '{"TV": {"total_vpe": 50000}, "TV_raw": {"noticias": [{"titulo": "Noticia 1", "vpe": 25000}], "total_vc": 80000}}'
```

### Endpoints Disponibles

- `POST /` - Generar gráficos
- `GET /grafico/<nombre>` - Obtener gráfico
- `GET /health` - Health check
- `GET /docs` - Documentación API

## 📁 Estructura

```
json-grafico1/
├── app/
│   ├── config/        # Configuración
│   ├── models/        # Modelos Pydantic
│   ├── routes/        # Endpoints
│   ├── services/      # Lógica de negocio
│   └── utils/         # Utilidades
├── tests/             # Tests unitarios
├── docs/              # Documentación
├── run.py             # Punto de entrada
└── README.md
```

## 🐳 Docker

```bash
# Desarrollo
docker-compose up

# Ver logs
docker-compose logs -f
```

## 🧪 Testing

```bash
pip install -r requirements-dev.txt
pytest
```

## 📄 Licencia

MIT License

---

⭐ Si este proyecto te ha sido útil, considera darle una estrella en GitHub!
