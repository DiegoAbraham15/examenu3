# ============================================================
# BLOQUE 3. APRENDIZAJE SUPERVISADO
# RANDOM FOREST
# ============================================================

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


def ejecutar_random_forest():

    datos = pd.read_csv("datos/envios_logistica.csv")

    print("\n" + "=" * 65)
    print("ACTIVIDAD 2: RANDOM FOREST")
    print("=" * 65)

    # Seleccionamos las variables independientes.

    variables = [
        "distancia_km",
        "peso_kg",
        "trafico",
        "preparacion_horas",
        "paquetes"
    ]

    X = datos[variables]

    # Seleccionamos la variable objetivo.

    y = datos["retraso"]

    # Dividimos los datos.

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("Entrenamiento:", len(X_train))
    print("Prueba:", len(X_test))

    # Creamos el modelo.

    modelo_rf = RandomForestClassifier(
        n_estimators=100,
        max_depth=18,
        min_samples_split=10,
        min_samples_leaf=5,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )

    # Entrenamos.

    print("\nENTRENANDO MODELO...")

    modelo_rf.fit(X_train, y_train)

    # Realizamos predicciones.

    predicciones = modelo_rf.predict(X_test)

    # Calculamos probabilidades.

    probabilidades = modelo_rf.predict_proba(X_test)[:, 1]

    # Calculamos metricas.

    accuracy = accuracy_score(y_test, predicciones)

    precision = precision_score(
        y_test, predicciones, zero_division=0
    )

    recall = recall_score(
        y_test, predicciones, zero_division=0
    )

    f1 = f1_score(
        y_test, predicciones, zero_division=0
    )

    print("\nRESULTADOS RANDOM FOREST")

    print("Accuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1-score:", f1)

    print("\nREPORTE:")
    print(
        classification_report(
            y_test,
            predicciones,
            zero_division=0
        )
    )

    # Matriz de confusion.

    matriz = confusion_matrix(
        y_test,
        predicciones,
        labels=[0, 1]
    )

    print("\nMATRIZ DE CONFUSION:")
    print(matriz)

    plt.figure(figsize=(7, 5))

    plt.imshow(matriz, cmap="Blues")

    plt.title("Matriz de confusion")

    plt.xlabel("Prediccion")
    plt.ylabel("Valor real")

    plt.xticks([0, 1], ["A tiempo", "Retrasado"])
    plt.yticks([0, 1], ["A tiempo", "Retrasado"])

    for i in range(2):
        for j in range(2):
            plt.text(
                j, i, matriz[i, j],
                ha="center",
                va="center"
            )

    plt.tight_layout()

    plt.savefig(
        "resultados/matriz_confusion.png"
    )

    plt.close()

    # Importancia de variables.

    importancias = pd.DataFrame({
        "variable": variables,
        "importancia": modelo_rf.feature_importances_
    }).sort_values(
        "importancia",
        ascending=False
    )

    print("\nIMPORTANCIA DE VARIABLES:")
    print(importancias)

    importancias.to_csv(
        "resultados/importancia_variables.csv",
        index=False
    )

    joblib.dump(
        modelo_rf,
        "modelos/random_forest.joblib"
    )


if __name__ == "__main__":
    ejecutar_random_forest()    