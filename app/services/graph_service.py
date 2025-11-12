"""
Servicio para generación de gráficos.
"""
import os
from typing import Dict, List, Optional
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

from app.config import Settings
from app.utils import clean_value, setup_logger

logger = setup_logger(__name__, 'graph_service.log')


class GraphService:
    """Servicio para generar diferentes tipos de gráficos."""

    def __init__(self, settings: Settings = Settings):
        """
        Inicializa el servicio de gráficos.

        Args:
            settings: Configuración de la aplicación
        """
        self.settings = settings
        self.settings.init_directories()

    def _save_figure(
        self,
        fig: plt.Figure,
        filename: str,
        transparent: bool = False
    ) -> str:
        """
        Guarda una figura en el directorio de gráficos.

        Args:
            fig: Figura de matplotlib a guardar
            filename: Nombre del archivo
            transparent: Si el fondo debe ser transparente

        Returns:
            str: Ruta completa del archivo guardado
        """
        path = self.settings.GRAPH_DIR / filename
        fig.savefig(
            path,
            dpi=self.settings.GRAPH_DPI,
            bbox_inches='tight',
            transparent=transparent
        )
        plt.close(fig)
        logger.info(f'✅ Gráfico guardado → {path}')
        return str(path)

    def generate_bar_chart(
        self,
        data: Dict[str, float],
        title: str,
        filename: str
    ) -> Optional[str]:
        """
        Genera un gráfico de barras vertical.

        Args:
            data: Diccionario con medios como claves y valores numéricos
            title: Título del gráfico
            filename: Nombre del archivo a guardar

        Returns:
            Optional[str]: Ruta del archivo generado o None si no hay datos
        """
        if not data or sum(data.values()) == 0:
            logger.warning(
                f"No hay datos válidos para generar el gráfico de barras: "
                f"{title}. Archivo: {filename}"
            )
            return None

        fig, ax = plt.subplots(figsize=(10, 6))

        medios = list(data.keys())
        valores = list(data.values())
        colors = self.settings.PALETTE[:len(medios)]

        bars = ax.bar(medios, valores, color=colors)

        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xlabel('Medios', fontsize=12)
        ax.set_ylabel('Valor', fontsize=12)

        # Formateador del eje Y: valor con separador de miles y símbolo €
        ax.yaxis.set_major_formatter(
            mticker.FuncFormatter(lambda x, _: f'{int(x):,} €'.replace(',', '.'))
        )

        # Etiquetas en las barras
        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height * 1.01,
                f'{int(height):,} €'.replace(',', '.'),
                ha='center',
                fontweight='bold',
                va='bottom'
            )

        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()

        return self._save_figure(fig, filename)

    def generate_pie_chart(
        self,
        data: Dict[str, float],
        title: str,
        filename: str
    ) -> Optional[str]:
        """
        Genera un gráfico de torta con leyenda detallada.

        Args:
            data: Diccionario con medios como claves y valores numéricos
            title: Título del gráfico
            filename: Nombre del archivo a guardar

        Returns:
            Optional[str]: Ruta del archivo generado o None si no hay datos
        """
        if not data or sum(data.values()) == 0:
            logger.warning(
                f"No hay datos válidos para generar el gráfico de torta: "
                f"{title}. Archivo: {filename}"
            )
            return None

        fig, ax = plt.subplots(figsize=(8, 7))

        valores = list(data.values())
        colors = self.settings.PALETTE[:len(data)]

        wedges, _, autotexts = ax.pie(
            valores,
            colors=colors,
            startangle=90,
            autopct='%1.0f%%',
            pctdistance=0.85,
            wedgeprops=dict(edgecolor='w', linewidth=2)
        )

        # Estilo de los porcentajes
        for text in autotexts:
            text.set_color('white')
            text.set_fontweight('bold')
            text.set_fontsize(12)

        ax.set_title(title, weight='bold', fontsize=16, pad=20)

        # Leyenda con valores formateados
        legend_labels = [
            f'{medio}: {int(valor):,} €'.replace(',', '.')
            for medio, valor in data.items()
        ]

        ax.legend(
            wedges,
            legend_labels,
            title="Leyenda de Valores",
            loc='upper center',
            bbox_to_anchor=(0.5, -0.02),
            ncol=2,
            fontsize='medium'
        )

        fig.tight_layout(rect=[0, 0.1, 1, 1])

        return self._save_figure(fig, filename, transparent=True)

    def generate_top_vpe_chart(
        self,
        noticias: List[Dict],
        medio: str,
        top_n: int = 10
    ) -> Optional[str]:
        """
        Genera un gráfico de barras horizontales con el Top N de noticias por VPE.

        Args:
            noticias: Lista de diccionarios con datos de noticias
            medio: Nombre del medio
            top_n: Número de noticias top a mostrar

        Returns:
            Optional[str]: Ruta del archivo generado o None si no hay datos
        """
        if not noticias:
            logger.info(
                f"No se encontraron noticias para el gráfico Top VPE de {medio}."
            )
            return None

        # Agrupar por título y sumar VPE
        vpe_por_titulo: Dict[str, float] = {}
        for noticia in noticias:
            titulo = noticia.get('titulo', 'Sin Título')
            vpe = clean_value(noticia.get('vpe', 0))
            vpe_por_titulo[titulo] = vpe_por_titulo.get(titulo, 0) + vpe

        # Ordenar y tomar los top N
        noticias_ordenadas = sorted(
            vpe_por_titulo.items(),
            key=lambda x: x[1],
            reverse=True
        )[:top_n]

        if not noticias_ordenadas:
            logger.info(
                f"No hay noticias con VPE válido para el gráfico Top VPE de {medio}."
            )
            return None

        nombres = [titulo for titulo, _ in noticias_ordenadas]
        valores = [vpe for _, vpe in noticias_ordenadas]

        fig, ax = plt.subplots(figsize=(10, 6))

        # Altura de barra dinámica
        num_bars = len(nombres)
        bar_height = 0.25 if num_bars == 1 else 0.7

        bars = ax.barh(
            nombres,
            valores,
            color=self.settings.PALETTE[0],
            height=bar_height
        )

        ax.set_title(f"Top VPE - {medio}", fontsize=16, fontweight='bold')

        # Formato del eje X
        ax.xaxis.set_major_formatter(
            mticker.FuncFormatter(lambda x, _: f'{int(x):,} €'.replace(',', '.'))
        )

        # Ajustar límite del eje X
        if valores:
            max_val = max(valores)
            if max_val == 0:
                ax.set_xlim(right=1)
            else:
                ax.set_xlim(right=max_val * 1.25)

        # Etiquetas en las barras
        for bar in bars:
            width = bar.get_width()
            max_val = max(valores) if valores else 0
            min_offset = 0.05 * ax.get_xlim()[1]
            dynamic_offset = 0.02 * max_val if max_val != 0 else min_offset
            label_x_pos = width + max(min_offset, dynamic_offset)

            ax.text(
                label_x_pos,
                bar.get_y() + bar.get_height() / 2,
                f'{int(width):,} €'.replace(',', '.'),
                va='center',
                ha='left',
                fontweight='bold'
            )

        ax.invert_yaxis()  # Mayor valor arriba
        fig.tight_layout()

        filename = f"top10_vpe_{medio.lower().replace(' ', '_')}.png"
        return self._save_figure(fig, filename)

    def process_media_data(
        self,
        data: Dict,
        host_url: str
    ) -> List[str]:
        """
        Procesa los datos de medios y genera todos los gráficos.

        Args:
            data: Datos de medios en formato diccionario
            host_url: URL base del servidor

        Returns:
            List[str]: Lista de URLs de los gráficos generados
        """
        generated_graphs: List[str] = []

        # 1. VPE por Medio
        data_vpe: Dict[str, float] = {}
        for medio in self.settings.MEDIOS:
            medio_data = data.get(medio, {})
            if "total_vpe" in medio_data:
                data_vpe[medio] = clean_value(medio_data["total_vpe"])
            else:
                logger.warning(
                    f"No se encontró 'total_vpe' para el medio '{medio}'. "
                    "Se omitirá para VPE."
                )

        if self.generate_bar_chart(data_vpe, "VPE por Medio", "vpe_barra.png"):
            generated_graphs.append(f"{host_url}/grafico/vpe_barra.png")

        if self.generate_pie_chart(data_vpe, "Distribución de VPE", "vpe_torta.png"):
            generated_graphs.append(f"{host_url}/grafico/vpe_torta.png")

        # 2. Impactos por Medio (usando total_vc de *_raw)
        data_imp: Dict[str, float] = {}
        for medio in self.settings.MEDIOS:
            raw_medio_data = data.get(f"{medio}_raw", {})
            if "total_vc" in raw_medio_data:
                data_imp[medio] = clean_value(raw_medio_data["total_vc"])
            else:
                logger.warning(
                    f"No se encontró 'total_vc' para el medio '{medio}' "
                    f"en '{medio}_raw'. Se omitirá para Impactos."
                )

        if self.generate_bar_chart(
            data_imp,
            "Impactos por Medio",
            "impactos_barra.png"
        ):
            generated_graphs.append(f"{host_url}/grafico/impactos_barra.png")

        if self.generate_pie_chart(
            data_imp,
            "Distribución de Impactos",
            "impactos_torta.png"
        ):
            generated_graphs.append(f"{host_url}/grafico/impactos_torta.png")

        # 3. Top 10 VPE por cada medio
        for medio in self.settings.MEDIOS:
            raw_data = data.get(f"{medio}_raw", {})
            noticias = raw_data.get("noticias", [])

            graph_path = self.generate_top_vpe_chart(noticias, medio)
            if graph_path:
                filename = os.path.basename(graph_path)
                generated_graphs.append(f"{host_url}/grafico/{filename}")

        return generated_graphs
