import os
import subprocess
import sys
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


def log(title):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


base_dir = os.path.dirname(os.path.abspath(__file__))
dataset_path = os.path.join(base_dir, "dataset_medico_ampliado.csv")
models_dir = os.path.join(base_dir, "models")
modelo_path = os.path.join(models_dir, "modelo_random_forest_ampliado.pkl")

try:
    # =========================
    # 1. CARGA DEL DATASET AMPLIADO
    # =========================
    log("1. CARGA DEL DATASET AMPLIADO")
    df = pd.read_csv(dataset_path)
    print(f"[OK] Dataset cargado: {df.shape[0]} filas, {df.shape[1]} columnas")

    # =========================
    # 2. SEPARAR FEATURES Y TARGET
    # =========================
    log("2. PREPARACION DE DATOS")
    X = df.drop("diagnostico", axis=1)
    y = df["diagnostico"]

    print(f"Features utilizadas ({len(X.columns)}):")
    for i, col in enumerate(X.columns, 1):
        print(f"   {i}. {col}")
    print(f"\nClases objetivo: {list(y.unique())}")

    # =========================
    # 3. DIVISIÓN TRAIN/TEST
    # =========================
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    print(f"\nSplit: Train {X_train.shape[0]} | Test {X_test.shape[0]}")

    # =========================
    # 4. ENTRENAMIENTO
    # =========================
    log("3. ENTRENAMIENTO DEL MODELO")
    model = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    print("[OK] Modelo entrenado")

    # =========================
    # 5. EVALUACIÓN
    # =========================
    log("4. EVALUACION")
    y_pred = model.predict(X_test)
    accuracy = model.score(X_test, y_test)
    print(f"Accuracy (Exactitud): {accuracy:.4f} ({accuracy * 100:.2f}%)\n")
    print("Classification Report:")
    print(classification_report(y_test, y_pred))
    print("Matriz de confusion:")
    print(confusion_matrix(y_test, y_pred))

    # =========================
    # 6. IMPORTANCIA DE VARIABLES
    # =========================
    log("5. IMPORTANCIA DE VARIABLES")
    imp_df = pd.DataFrame({
        "Feature": X.columns,
        "Importancia (%)": (model.feature_importances_ * 100).round(2),
    }).sort_values("Importancia (%)", ascending=False)
    print(imp_df.head(15).to_string(index=False))

    # =========================
    # 7. GUARDAR MODELO
    # =========================
    log("6. GUARDANDO MODELO")
    os.makedirs(models_dir, exist_ok=True)
    artefacto = {
        "model": model,
        "features": list(X.columns),
    }
    joblib.dump(artefacto, modelo_path)
    print(f"[OK] Modelo guardado en: {modelo_path}")

except FileNotFoundError:
    log("ERROR")
    print(f"[ERROR] No se encontro '{dataset_path}'")
    print("Ejecuta primero '1.Crear_dataset.py'")
    sys.exit(1)