
import pandas as pd
import numpy as np

# C.Dataset
def cargar_datos(ruta):
    return pd.read_excel(ruta)

# Calc. indicadores
def calcular_indicadores(df):
    datos = df.copy()

    datos["tasa_entrega_pct"] = np.round(
        datos["envios_entregados"] /
        datos["envios_programados"] * 100, 2
    )

    datos["entregas_por_vehiculo"] = np.round(
        datos["envios_entregados"] /
        datos["vehiculos_en_ruta"], 2
    )

    datos["costo_por_entrega"] = np.round(
        datos["costo_operativo_diario"] /
        datos["envios_entregados"], 2
    )

    datos["alerta_registro"] = np.where(
        datos["envios_entregados"] > datos["envios_programados"],
        "Revisar", "Sin observación"
    )

    return datos
