# 📘 Documentación de API - JSON Gráfico

## Tabla de Contenidos

- [Introducción](#introducción)
- [Endpoints](#endpoints)
- [Modelos de Datos](#modelos-de-datos)
- [Ejemplos de Uso](#ejemplos-de-uso)
- [Códigos de Error](#códigos-de-error)

## Introducción

La API de JSON Gráfico proporciona endpoints para generar gráficos estadísticos a partir de datos de medios de comunicación.

**Base URL**: `http://localhost:10000`

**Content-Type**: `application/json`

## Endpoints

### 1. Generar Gráficos

Genera múltiples gráficos a partir de datos de medios.

**Endpoint**: `POST /`

**Request Body**:

```json
{
  "TV": {
    "total_vpe": 50000
  },
  "TV_raw": {
    "noticias": [
      {
        "titulo": "Noticia principal",
        "vpe": 25000
      }
    ],
    "total_vc": 80000
  },
  "Radio": {
    "total_vpe": 30000
  },
  "Radio_raw": {
    "noticias": [],
    "total_vc": 50000
  }
}
```

**Response** (200 OK):

```json
{
  "status": "ok",
  "archivos_generados": [
    "http://localhost:10000/grafico/vpe_barra.png",
    "http://localhost:10000/grafico/vpe_torta.png",
    "http://localhost:10000/grafico/impactos_barra.png",
    "http://localhost:10000/grafico/impactos_torta.png",
    "http://localhost:10000/grafico/top10_vpe_tv.png"
  ]
}
```

---

### 2. Obtener Gráfico

Descarga un gráfico específico generado.

**Endpoint**: `GET /grafico/<nombre>`

**Parámetros**:
- `nombre` (path): Nombre del archivo del gráfico

**Ejemplo**: `GET /grafico/vpe_barra.png`

**Response**: Archivo PNG del gráfico (200 OK)

**Error** (404 Not Found):

```json
{
  "error": "Archivo no encontrado"
}
```

---

### 3. Health Check

Verifica el estado del servicio.

**Endpoint**: `GET /health`

**Response** (200 OK):

```json
{
  "status": "healthy",
  "service": "json-grafico",
  "version": "2.0.0"
}
```

---

### 4. Documentación

Obtiene información de los endpoints disponibles.

**Endpoint**: `GET /docs`

**Response** (200 OK):

```json
{
  "version": "2.0.0",
  "endpoints": {
    "POST /": {
      "description": "Genera gráficos a partir de datos JSON",
      "content_type": "application/json"
    },
    "GET /grafico/<nombre>": {
      "description": "Obtiene un gráfico generado"
    }
  }
}
```

---

## Modelos de Datos

### NoticiaData

Representa una noticia individual.

```python
{
  "titulo": str,      # Título de la noticia
  "vpe": float,       # Valor Publicitario Equivalente
  "vc": float         # Valor de Cobertura (opcional)
}
```

### MediaData

Datos agregados de un medio.

```python
{
  "total_vpe": float  # Total VPE del medio
}
```

### MediaDataRaw

Datos detallados de un medio con noticias.

```python
{
  "noticias": [NoticiaData],  # Lista de noticias
  "total_vc": float           # Total Valor de Cobertura
}
```

---

## Ejemplos de Uso

### Python con requests

```python
import requests
import json

url = "http://localhost:10000/"
data = {
    "TV": {"total_vpe": 50000},
    "TV_raw": {
        "noticias": [
            {"titulo": "Noticia 1", "vpe": 25000}
        ],
        "total_vc": 80000
    }
}

response = requests.post(url, json=data)
result = response.json()

print(f"Status: {result['status']}")
print(f"Gráficos generados: {len(result['archivos_generados'])}")

# Descargar un gráfico
graph_url = result['archivos_generados'][0]
graph_response = requests.get(graph_url)

with open('grafico.png', 'wb') as f:
    f.write(graph_response.content)
```

### cURL

```bash
# Generar gráficos
curl -X POST http://localhost:10000/ \
  -H "Content-Type: application/json" \
  -d '{
    "TV": {"total_vpe": 50000},
    "TV_raw": {
      "noticias": [{"titulo": "Noticia 1", "vpe": 25000}],
      "total_vc": 80000
    }
  }'

# Descargar gráfico
curl http://localhost:10000/grafico/vpe_barra.png \
  --output vpe_barra.png
```

### JavaScript (Fetch API)

```javascript
const data = {
  TV: { total_vpe: 50000 },
  TV_raw: {
    noticias: [{ titulo: "Noticia 1", vpe: 25000 }],
    total_vc: 80000
  }
};

fetch('http://localhost:10000/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify(data),
})
  .then(response => response.json())
  .then(result => {
    console.log('Success:', result);
    // Descargar primer gráfico
    window.open(result.archivos_generados[0]);
  })
  .catch(error => {
    console.error('Error:', error);
  });
```

---

## Códigos de Error

| Código | Descripción | Causa |
|--------|-------------|-------|
| 200 | OK | Operación exitosa |
| 400 | Bad Request | Datos inválidos o JSON malformado |
| 404 | Not Found | Gráfico no encontrado |
| 415 | Unsupported Media Type | Content-Type incorrecto |
| 500 | Internal Server Error | Error del servidor |

### Ejemplo de Error

```json
{
  "error": "El cuerpo de la solicitud está vacío o no es JSON válido"
}
```

---

## Tipos de Gráficos Generados

### 1. VPE por Medio

**Archivos**: `vpe_barra.png`, `vpe_torta.png`

Muestra la distribución del Valor Publicitario Equivalente entre los medios.

### 2. Impactos por Medio

**Archivos**: `impactos_barra.png`, `impactos_torta.png`

Muestra la distribución del Valor de Cobertura entre los medios.

### 3. Top 10 VPE por Medio

**Archivos**: `top10_vpe_<medio>.png`

Ranking de las 10 noticias con mayor VPE para cada medio.

Medios soportados:
- TV
- Radio
- Prensa
- Medios Digitales

---

## Notas Adicionales

- Todos los valores monetarios se formatean con el símbolo € después del número
- Los gráficos se generan con una resolución de 300 DPI
- Los archivos se almacenan en el directorio `graficos/`
- Los logs de la aplicación se guardan en `logs/`

---

## Soporte

Para reportar issues o solicitar features:
- GitHub Issues: [https://github.com/tu-usuario/json-grafico1/issues](https://github.com/tu-usuario/json-grafico1/issues)
