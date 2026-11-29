# src/certifi.py
import os

def where():
    """Devuelve la ruta al archivo cacert.pem empaquetado con la app."""
    return os.path.join(os.path.dirname(__file__), "cacert.pem")