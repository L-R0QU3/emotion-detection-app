"""
Módulo para la detección de emociones (simulación).
"""

def emotion_detector(text_to_analyze):
    """
    Simula la detección de emociones.
    Retorna un diccionario con las puntuaciones de emociones y la dominante.
    """
    if not text_to_analyze or text_to_analyze.strip() == "":
        return None

    output = {
        'anger': 0.1,
        'disgust': 0.05,
        'fear': 0.2,
        'joy': 0.75,
        'sadness': 0.0,
        'dominant_emotion': 'joy'
    }
    return output
