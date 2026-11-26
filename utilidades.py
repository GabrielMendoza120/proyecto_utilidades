"""Módulo de utilidades para operaciones con fechas y cadenas de texto."""

from datetime import datetime, timedelta
import calendar


def fecha_semana_despues(fecha_str: str) -> str:
    """Recibe una fecha en formato 'YYYY-MM-DD' y devuelve la fecha una semana después."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
    nueva_fecha = fecha + timedelta(days=7)
    return nueva_fecha.strftime("%Y-%m-%d")


def fecha_mes_antes(fecha_str: str) -> str:
    """Recibe una fecha en formato 'YYYY-MM-DD' y devuelve la fecha un mes antes."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
    
    if fecha.month == 1:
        anio = fecha.year - 1
        mes = 12
    else:
        anio = fecha.year
        mes = fecha.month - 1
        
    ultimo_dia_mes = calendar.monthrange(anio, mes)[1]
    dia = min(fecha.day, ultimo_dia_mes)
    
    nueva_fecha = fecha.replace(year=anio, month=mes, day=dia)
    return nueva_fecha.strftime("%Y-%m-%d")


def comparar_cadenas(cad1: str, cad2: str) -> tuple[bool, bool, bool]:
    """Compara dos cadenas y devuelve una tupla: (misma_longitud, iguales, iguales_sin_mayusculas)."""
    misma_longitud = len(cad1) == len(cad2)
    son_iguales = cad1 == cad2
    iguales_sin_mayus = cad1.lower() == cad2.lower()
    return (misma_longitud, son_iguales, iguales_sin_mayus)


def contar_palabra(texto: str, palabra: str) -> int:
    """Cuenta cuántas veces aparece una palabra en un texto ignorando mayúsculas."""
    texto_limpio = texto.lower()
    palabra_limpia = palabra.lower().strip()
    
    for signo in ".,;:!?¿¡\"'()":
        texto_limpio = texto_limpio.replace(signo, " ")
        
    palabras = texto_limpio.split()
    return palabras.count(palabra_limpia)


def nombre_mayusculas(nombre: str) -> str:
    """Convierte un nombre completo a mayúsculas."""
    return nombre.upper()
