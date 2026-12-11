# -*- coding: utf-8 -*-
"""
Funciones auxiliares.
Fundamentos de Internet - Trabajo 1C - Curso 2026/27
"""

import random
import socket
import hashlib
from datetime import datetime

# Rango en el que el servidor elige los puertos trampa
PUERTO_MIN = 20000
PUERTO_MAX = 20999


def puerto_aleatorio(usados=()):
    """Devuelve un puerto TCP libre del rango [PUERTO_MIN, PUERTO_MAX]
    que no esté en la lista 'usados'."""
    while True:
        puerto = random.randint(PUERTO_MIN, PUERTO_MAX)
        if puerto in usados:
            continue
        prueba = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            prueba.bind(("", puerto))
            return puerto
        except OSError:
            continue
        finally:
            prueba.close()


def resumen_sha256(texto):
    """Devuelve el resumen SHA-256 (en hexadecimal) de una cadena."""
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def fecha_actual():
    """Devuelve la fecha y hora actuales como 'AAAA-MM-DD hh:mm:ss'."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def limpiar(texto, maximo=40):
    """Prepara un texto recibido para guardarlo en una línea del registro:
    quita saltos de línea y ';', y lo recorta a 'maximo' caracteres."""
    texto = texto.replace("\r", " ").replace("\n", " ").replace(";", ",").strip()
    return texto[:maximo] if texto else "-"
