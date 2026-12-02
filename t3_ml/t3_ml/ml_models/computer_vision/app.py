import os
import cv2
from flask import Flask, render_template, Response, jsonify

app = Flask(__name__)

# Ruta absoluta para evitar errores al cargar el XML desde cualquier carpeta
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CASCADE_PATH = os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml")
face_cascade = cv2.CascadeClassifier(CASCADE_PATH)

if face_cascade.empty():
    raise RuntimeError("No se pudo cargar haarcascade_frontalface_default.xml")

camera = None
camera_active = False
faces_detected = 0


def get_camera():
    global camera
    if camera is None or not camera.isOpened():
        camera = cv2.VideoCapture(0)
    return camera


def generate_frames():
    global faces_detected, camera_active
    while camera_active:
        cam = get_camera()
        success, frame = cam.read()
        if not success:
            break

        # 1. Convertir fotograma a escala de grises
        gray_vid = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # 2. Detectar rostros
        faces = face_cascade.detectMultiScale(
            gray_vid, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40)
        )
        faces_detected = len(faces)

        # 3. Dibujar rectángulo sobre el fotograma actual (frame)
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 136), 2)
            cv2.putText(
                frame,
                "Rostro",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 136),
                2,
            )

        # 4. Codificar fotograma como JPEG para transmisión web
        ret, buffer = cv2.imencode(".jpg", frame)
        if not ret:
            continue

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + buffer.tobytes() + b"\r\n"
        )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    if not camera_active:
        return "", 204
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )


@app.route("/toggle_camera", methods=["POST"])
def toggle_camera():
    global camera_active, camera, faces_detected
    camera_active = not camera_active

    if not camera_active and camera is not None:
        camera.release()
        camera = None
        faces_detected = 0

    return jsonify({"active": camera_active})


@app.route("/status")
def status():
    return jsonify({"active": camera_active, "faces": faces_detected})


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)