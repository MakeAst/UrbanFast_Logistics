# UrbanFast Logistics S.A.

Proyecto de análisis de datos - Semana 8
Ciencia de Datos - IACC
Autor: Mauricio Moreno

## Objetivo

Analizar el desempeño logístico de las entregas de última milla y generar información de apoyo para las áreas de Operaciones y Gestión y Control.

## Dataset

200 registros y 10 variables operacionales, correspondientes al período febrero-agosto de 2025.

## Estructura del proyecto

- UrbanFast_Logistics.ipynb: notebook principal.
- funciones_analisis.py: carga de datos e indicadores.
- funciones_estadisticas.py: correlaciones y procesamiento paralelo.
- funciones_visualizacion.py: generación del dashboard.
- dataset_set_C_logistica_ultima_milla.xlsx: datos originales.
- reporte_operaciones.xlsx: reporte operacional.
- reporte_gestion_control.xlsx: reporte de gestión.
- dashboard_logistico.png: visualización de resultados.
- requirements.txt: dependencias y versiones de las librerías.
- Mauricio_Moreno_Unidad3.pdf: informe final del proyecto.

## Ejecución

1. Descargar los archivos del repositorio.
2. Abrir el notebook en Google Colab.
3. Cargar el dataset y el archivo requirements.txt.
4. Instalar las dependencias desde una celda de código con `%pip install -r requirements.txt`, si el entorno no dispone de las versiones indicadas.
5. Reiniciar el entorno si la instalación lo requiere.
6. Ejecutar las celdas del notebook en orden.
7. Revisar los indicadores, gráficos y reportes generados.

## Librerías

- Pandas: procesamiento de datos.
- NumPy: cálculos numéricos.
- SciPy: análisis estadístico.
- Joblib: procesamiento paralelo.
- Matplotlib: visualización de datos.
- OpenPyXL: manejo de archivos Excel.

Las versiones utilizadas se encuentran en requirements.txt.

## Resultados principales

- Tasa de entrega: 96,34%.
- Registros con cumplimiento de plazos: 50%.
- Tiempo promedio de entrega: 6,42 horas.
- Centro con mayor cumplimiento: CD Norte.
- Zona con mayor tiempo de entrega: Rural.

## Dashboard

![Dashboard operacional](dashboard_logistico.png)

## Limitaciones

Se identificaron 85 registros con entregas superiores a las programadas. Se conservaron los datos originales y se incorporaron alertas para su revisión.

## Uso académico

Proyecto desarrollado para la asignatura Ciencia de Datos, Instituto Profesional IACC, 2026.
