# ============================================================
# BLOQUE 2. GENERACION DE DATOS
# ============================================================

import numpy as np
import pandas as pd
from config import TOTAL_ENVIOS


def ejecutar_generacion_datos():

    print("\nGENERANDO DATOS DE ENVIOS...")

    distancia_km = np.random.uniform(
        1, 1500, TOTAL_ENVIOS
    )

    peso_kg = np.random.uniform(
        0.1, 40, TOTAL_ENVIOS
    )

    trafico = np.random.randint(
        1, 11, TOTAL_ENVIOS
    )

    preparacion_horas = np.random.uniform(
        0.1, 12, TOTAL_ENVIOS
    )

    paquetes = np.random.randint(
        1, 21, TOTAL_ENVIOS
    )

    # Creamos la puntuacion de riesgo.

    puntuacion = (
        -3.8
        + 0.85 * (distancia_km / 100)
        + 0.32 * (trafico - 5)
        + 0.55 * (preparacion_horas - 2)
        + 0.08 * ((peso_kg - 20) / 5)
        + 0.18 * (paquetes - 2)
    )

    # Convertimos puntuacion en probabilidad.

    probabilidad = 1 / (1 + np.exp(-puntuacion))

    # Generamos la variable objetivo.

    retraso = (
        np.random.random(TOTAL_ENVIOS) < probabilidad
    ).astype(int)

    # Construimos DataFrame.

    datos = pd.DataFrame({
        "distancia_km": distancia_km,
        "peso_kg": peso_kg,
        "trafico": trafico,
        "preparacion_horas": preparacion_horas,
        "paquetes": paquetes,
        "retraso": retraso
    })

    print("\nPRIMEROS REGISTROS:")
    print(datos.head())

    print("\nINFORMACION:")
    print(datos.info())

    print("\nRESUMEN:")
    print(datos.describe())

    print("\nDISTRIBUCION DE RETRASOS:")
    print(datos["retraso"].value_counts())

    # Guardamos los datos.

    datos.to_csv(
        "datos/envios_logistica.csv",
        index=False
    )

    print("\nDATOS GENERADOS:", len(datos))

    return datos


if __name__ == "__main__":
    ejecutar_generacion_datos()