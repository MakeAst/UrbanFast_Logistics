# UrbanFast Logistics S.A.

Proyecto de análisis de datos - Semana 8
Ciencia de Datos - IACC
Autor: Mauricio Moreno

## Objetivo

Analizar el desempeño logístico de las entregas de última
milla y generar información de apoyo para las áreas de
Operaciones y Gestión y Control.

## Dataset

200 registros y 10 variables operacionales,
correspondientes al período febrero-agosto de 2025.

## Estructura del proyecto

- UrbanFast_Logistics.ipynb: notebook principal.
- funciones_analisis.py: carga de datos e indicadores.
- funciones_estadisticas.py: correlaciones y procesamiento paralelo.
- funciones_visualizacion.py: generación del dashboard.
- dataset_set_C_logistica_ultima_milla.xlsx: datos originales.
- reporte_operaciones.xlsx: reporte operacional.
- reporte_gestion_control.xlsx: reporte de gestión.
- dashboard_logistico.png: visualización de resultados.
- requirements.txt: dependencias del proyecto.

## Ejecución

1. Abrir el notebook en Google Colab.
2. Cargar el dataset original.
3. Ejecutar las celdas en orden.
4. Revisar los indicadores, gráficos y reportes generados.

## Resultados principales

- Tasa de entrega: 96,34%.
- Cumplimiento de plazos: 50%.
- Tiempo promedio de entrega: 6,42 horas.
- Centro con mayor cumplimiento: CD Norte.
- Zona con mayor tiempo de entrega: Rural.

## Dashboard

![Dashboard operacional](dashboard_logistico.png)

## Limitaciones

Se identificaron 85 registros con entregas superiores
a las programadas. Se conservaron los datos originales
y se incorporaron alertas para su revisión.

## Uso académico

Proyecto desarrollado para la asignatura Ciencia de Datos,
Instituto Profesional IACC, 2026.
