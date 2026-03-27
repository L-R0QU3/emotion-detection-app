"""
Servidor Flask para la aplicación de detección de emociones.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route('/')
def index():
    """Página principal con el formulario."""
    return render_template('index.html')

@app.route('/emotionDetector', methods=['POST'])
def detect_emotion():
    """
    Endpoint que recibe el texto y devuelve las emociones detectadas.
    """
    text = request.form.get('text', '')
    result = emotion_detector(text)
    if result is None:
        return "Texto vacío. Por favor ingresa algún texto.", 400
    emotions = ", ".join(
        [f"{k}: {v}" for k, v in result.items() if k != 'dominant_emotion']
    )
    return (f"Emociones detectadas: {emotions}. "
            f"La emoción dominante es {result['dominant_emotion']}.")

if __name__ == '__main__':
    app.run(debug=True)
