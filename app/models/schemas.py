"""
Esquemas de validación de datos usando Pydantic.
"""
from typing import List, Dict, Optional, Any
from pydantic import BaseModel, Field, field_validator


class NoticiaData(BaseModel):
    """Datos de una noticia individual."""
    titulo: str = Field(..., description="Título de la noticia")
    vpe: float = Field(default=0.0, description="Valor Publicitario Equivalente")
    vc: Optional[float] = Field(default=0.0, description="Valor de Cobertura")

    class Config:
        json_schema_extra = {
            "example": {
                "titulo": "Noticia importante",
                "vpe": 1500.50,
                "vc": 2000.00
            }
        }


class MediaDataRaw(BaseModel):
    """Datos raw de un medio con lista de noticias."""
    noticias: List[NoticiaData] = Field(default_factory=list)
    total_vc: float = Field(default=0.0, description="Total Valor de Cobertura")

    class Config:
        json_schema_extra = {
            "example": {
                "noticias": [
                    {"titulo": "Noticia 1", "vpe": 1500.50, "vc": 2000.00}
                ],
                "total_vc": 2000.00
            }
        }


class MediaData(BaseModel):
    """Datos agregados de un medio."""
    total_vpe: float = Field(default=0.0, description="Total VPE del medio")

    class Config:
        json_schema_extra = {
            "example": {
                "total_vpe": 15000.50
            }
        }


class GraphRequest(BaseModel):
    """
    Esquema de la petición para generar gráficos.

    Estructura esperada:
    {
        "Medios Digitales": {"total_vpe": 10000},
        "Medios Digitales_raw": {"noticias": [...], "total_vc": 5000},
        "Prensa": {"total_vpe": 8000},
        "Prensa_raw": {"noticias": [...], "total_vc": 4000},
        ...
    }
    """
    # Usamos Dict[str, Any] porque la estructura es dinámica
    # y depende de los nombres de los medios
    data: Dict[str, Any] = Field(..., description="Datos de medios y noticias")

    @field_validator('data')
    @classmethod
    def validate_media_data(cls, v: Dict[str, Any]) -> Dict[str, Any]:
        """Valida que los datos contengan al menos un medio."""
        if not v:
            raise ValueError("Los datos no pueden estar vacíos")
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "data": {
                    "TV": {"total_vpe": 10000},
                    "TV_raw": {
                        "noticias": [
                            {"titulo": "Noticia TV", "vpe": 5000}
                        ],
                        "total_vc": 8000
                    }
                }
            }
        }


class GraphResponse(BaseModel):
    """Respuesta de la generación de gráficos."""
    status: str = Field(..., description="Estado de la operación")
    archivos_generados: List[str] = Field(
        default_factory=list,
        description="Lista de URLs de los gráficos generados"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "status": "ok",
                "archivos_generados": [
                    "http://localhost:10000/grafico/vpe_barra.png",
                    "http://localhost:10000/grafico/vpe_torta.png"
                ]
            }
        }
