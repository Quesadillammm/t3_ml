#!/usr/bin/env bash
set -e

ROOT_DIR="t3_ml"

# Crear carpetas principales
mkdir -p "$ROOT_DIR/.venv"
mkdir -p "$ROOT_DIR/data_load"
mkdir -p "$ROOT_DIR/ml_models/chatbot"
mkdir -p "$ROOT_DIR/ml_models/computer_vision"
mkdir -p "$ROOT_DIR/ml_models/random_forest"

# Crear estructura de linear_regression -> backend
mkdir -p "$ROOT_DIR/ml_models/linear_regression/backend/model"
touch "$ROOT_DIR/ml_models/linear_regression/backend/Dockerfile"
touch "$ROOT_DIR/ml_models/linear_regression/backend/main.py"
touch "$ROOT_DIR/ml_models/linear_regression/backend/requirements.txt"
touch "$ROOT_DIR/ml_models/linear_regression/backend/train.py"

# Crear estructura de linear_regression -> frontend (Django)
mkdir -p "$ROOT_DIR/ml_models/linear_regression/frontend/app_prediccion"
mkdir -p "$ROOT_DIR/ml_models/linear_regression/frontend/config"
touch "$ROOT_DIR/ml_models/linear_regression/frontend/db.sqlite3"
touch "$ROOT_DIR/ml_models/linear_regression/frontend/Dockerfile"
touch "$ROOT_DIR/ml_models/linear_regression/frontend/manage.py"
touch "$ROOT_DIR/ml_models/linear_regression/frontend/requirements.txt"

echo "Estructura creada exitosamente en ./$ROOT_DIR"