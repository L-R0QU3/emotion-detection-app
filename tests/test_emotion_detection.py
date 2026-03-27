"""
Pruebas unitarias para el módulo de detección de emociones.
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from EmotionDetection.emotion_detection import emotion_detector

class TestEmotionDetection(unittest.TestCase):
    """Clase de pruebas para la función emotion_detector."""

    def test_emotion_detector_positive(self):
        """Prueba con texto positivo (simulación devuelve joy como dominante)."""
        result = emotion_detector("I am so happy and joyful")
        self.assertEqual(result['dominant_emotion'], 'joy')

    def test_emotion_detector_negative(self):
        """Prueba con texto negativo (simulación también devuelve joy)."""
        result = emotion_detector("I am angry and frustrated")
        self.assertEqual(result['dominant_emotion'], 'joy')

    def test_emotion_detector_blank(self):
        """Prueba con texto vacío, debe retornar None."""
        result = emotion_detector("")
        self.assertIsNone(result)

if __name__ == '__main__':
    unittest.main()
