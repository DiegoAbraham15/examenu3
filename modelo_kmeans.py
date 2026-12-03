# ============================================================
# BLOQUE 4. APRENDIZAJE NO SUPERVISADO
# K-MEANS
# ============================================================

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans


def ejecutar_kmeans():

    datos = pd.read_csv("datos/envios_logistica.csv")

    variables = [
        "distancia_km",
        "peso_kg",
        "trafico",
        "preparacion_horas",
        "paquetes"
    ]

    print("\n" + "=" * 65)
    print("ACTIVIDAD 3: K-MEANS")
    print("=" * 65)

    # Seleccionamos las variables.

    X_kmeans = datos[variables]

    # Estandarizamos.

    escalador = StandardScaler()

    X_escalado = escalador.fit_transform(X_kmeans)

    # Creamos el modelo.

    modelo_kmeans = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    # Entrenamos y obtenemos grupos.

    datos["cluster"] = modelo_kmeans.fit_predict(
        X_escalado
    )

    # Contamos los registros por grupo.

    print("\nCANTIDAD POR CLUSTER:")

    print(
        datos["cluster"].value_counts().sort_index()
    )

    # Analizamos los perfiles.

    perfil = datos.groupby("cluster")[
        variables + ["retraso"]
    ].mean()

    perfil["porcentaje_retrasos"] = (
        datos.groupby("cluster")["retraso"].mean() * 100
    )

    print("\nPERFILES DE CLUSTERS:")
    print(perfil)

    perfil.to_csv(
        "resultados/perfil_clusters.csv"
    )

    # Grafica de dispersion.

    muestra = datos.sample(
        15000,
        random_state=42
    )

    plt.figure(figsize=(9, 6))

    plt.scatter(
        muestra["distancia_km"],
        muestra["peso_kg"],
        c=muestra["cluster"],
        alpha=0.5
    )

    plt.xlabel("Distancia km")
    plt.ylabel("Peso kg")

    plt.title("Segmentacion de envios")

    plt.savefig(
        "resultados/segmentacion_kmeans.png"
    )

    plt.close()

    # Guardamos modelo y escalador.

    joblib.dump(
        modelo_kmeans,
        "modelos/kmeans.joblib"
    )

    joblib.dump(
        escalador,
        "modelos/escalador.joblib"
    )

    # Guardamos envios segmentados.

    datos.to_csv(
        "resultados/envios_segmentados.csv",
        index=False
    )

    return datos


if __name__ == "__main__":
    ejecutar_kmeans()