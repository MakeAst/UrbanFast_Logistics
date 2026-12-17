
import pandas as pd
from scipy.stats import pearsonr
from joblib import Parallel, delayed

# Correlaciones Pearson
def calcular_correlacion(df, variable, objetivo):
    r, p = pearsonr(df[variable], df[objetivo])

    return {
        "Variable": variable,
        "Correlacion": round(r, 4),
        "Valor_p": round(p, 4)
    }

# Proc. paralelo
def analizar_correlaciones(df):
    variables = [
        "envios_programados",
        "envios_entregados",
        "vehiculos_en_ruta",
        "incidencias",
        "costo_operativo_diario"
    ]

    resultados = Parallel(n_jobs=2)(
        delayed(calcular_correlacion)(
            df, var, "tiempo_promedio_entrega_hr"
        )
        for var in variables
    )

    return pd.DataFrame(resultados)
