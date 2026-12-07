"""Carga de los datos del proyecto con comprobación de huella.

Lo usan varios análisis. Si cambias algo aquí, los análisis cerrados se
reproducen con su etiqueta de Git, que guarda la versión de este archivo.
"""

import hashlib
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "datos"

# Huellas sha256 anotadas en la exploración (EXPLORACION.md): "archivo": "huella"
HUELLAS = {}


def huella(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def cargar(nombre):
    """Lee datos/<nombre> y para si su huella no es la anotada en la exploración."""
    ruta = DATOS / nombre
    if nombre not in HUELLAS:
        raise KeyError(f"{nombre} no tiene huella en HUELLAS: explora los datos primero")
    if huella(ruta) != HUELLAS[nombre]:
        raise ValueError(f"{nombre} ha cambiado: su huella no coincide con la de la exploración")
    return pd.read_csv(ruta)
