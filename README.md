<div align="center">

# 🧠 Taller 3 Final — Extracción de Datos y Machine Learning (`t3_ml_final`) 🚀

**Proyecto integral de Ciencia de Datos e Inteligencia Artificial** que abarca flujos completos de ingestión de datos desde múltiples fuentes y el despliegue en la nube de modelos predictivos, visión por computador y un bot conversacional.

👨‍💻 **Desarrollado por:** Andrés Camilo Córdoba Ramírez

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

</div>

---

## 🌐 Despliegues en Producción

Explora las tres aplicaciones desplegadas y funcionando en tiempo real:

| Modelo / Aplicación | 🛠️ Stack Tecnológico | ☁️ Plataforma | 🔗 Acceso Directo |
| :--- | :--- | :--- | :--- |
| 🩺 **1. Predicción de Enfermedades** *(Random Forest)* | Python, Scikit-learn, Streamlit | Streamlit Cloud | [🚀 Abrir App](https://kowawrvexu99jmljhrwv3a.streamlit.app/) |
| 🏠 **2. Predicción de Precios de Vivienda** *(Regresión Lineal)* | FastAPI, Docker, Django | Render | [🚀 Abrir App](https://prediccion-vivienda-ml.onrender.com/) |
| 👁️ **3. Detector de Rostros en Tiempo Real** *(Visión Artificial)* | Python, OpenCV, Flask | Render | [🚀 Abrir App](https://detector-rostros-opencv.onrender.com/) |

---

## 🗂️ Estructura del Proyecto

```text
t3_ml_final/
├── 📂 data_load/                          # Notebooks de extracción e ingestión de datos
│   ├── 📂 data/                           # Conjuntos de datos locales
│   ├── 📗 1.load_excel.ipynb              # Carga de datos desde archivos Excel (.xlsx)
│   ├── 📄 2.load_csv.ipynb                # Lectura y procesamiento de archivos CSV
│   ├── 🔌 3.load_api.ipynb                # Consumo de datos mediante APIs REST
│   └── 🕷️ 4.load_webscraping.ipynb        # Extracción automatizada vía Web Scraping
│
├── 📂 ml_models/                          # Modelos de Machine Learning y aplicaciones
│   ├── 🤖 chatbot/                        # Bot interactivo de Telegram
│   │   └── 🐍 bot.py                      # Lógica de comandos y respuestas (pyTelegramBotAPI)
│   │
│   ├── 👁️ computer_vision/                # Detección facial con OpenCV
│   │   ├── 📂 templates/index.html        # Interfaz web del detector
│   │   ├── 🐍 app.py                      # Servidor Flask y procesamiento de video
│   │   ├── 📋 haarcascade_frontalface_default.xml
│   │   └── 📓 main.ipynb                  # Experimentación de visión artificial
│   │
│   ├── 🏠 linear_regression/              # Predicción de precios de vivienda
│   │   ├── 📂 backend/                    # API de entrenamiento e inferencia contenerizada
│   │   │   ├── 🐳 Dockerfile
│   │   │   ├── 🐍 main.py
│   │   │   ├── 🐍 train.py
│   │   │   └── 📦 requirements.txt
│   │   └── 📂 frontend/                   # Interfaz web desarrollada en Django
│   │       ├── 📂 app_prediccion/
│   │       └── 📂 config/
│   │
│   └── 🌲 random_forest/                  # Clasificación médica con Random Forest
│       ├── 📂 data/                       # Dataset médico ampliado
│       ├── 📂 models/                     # Modelo entrenado serializado
│       ├── 🐍 1.Crear_dataset.py          # Generación y preparación del dataset
│       ├── 🐍 2.Entrenar_modelo.py        # Entrenamiento del clasificador Random Forest
│       ├── 🐍 3.Predecir_enfermedad.py    # Interfaz interactiva (Streamlit)
│       └── 📦 requirements.txt
│
├── 📦 requirements.txt                    # Dependencias globales del proyecto
├── ⚙️ structure.sh                        # Script de estructura de directorios
└── 📖 README.md                           # Documentación principal
