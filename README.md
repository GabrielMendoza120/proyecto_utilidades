# Proyecto: Módulo de Utilidades en Python

Este proyecto implementa un módulo propio llamado `utilidades.py` utilizando la biblioteca estándar de Python (`datetime` y `calendar`), junto con un programa principal (`main.py`) que importa y pone a prueba sus funciones de forma interactiva.

## Estructura del Proyecto

```text
proyecto_utilidades/
│
├── utilidades.py      # Módulo con funciones de fechas y cadenas
├── main.py           # Programa principal con menú repetitivo
└── README.md         # Documentación del proyecto
```

## Funciones incluidas en `utilidades.py`

1. **`fecha_semana_despues(fecha_str)`**: Recibe una fecha en formato `YYYY-MM-DD` y retorna la fecha correspondiente a 7 días después.
2. **`fecha_mes_antes(fecha_str)`**: Recibe una fecha en formato `YYYY-MM-DD` y retorna la fecha correspondiente a un mes antes.
3. **`comparar_cadenas(cad1, cad2)`**: Compara dos textos y devuelve una tupla de 3 booleanos: `(misma_longitud, iguales, iguales_sin_mayusculas)`.
4. **`contar_palabra(texto, palabra)`**: Cuenta las apariciones de una palabra dentro de un texto sin distinguir entre mayúsculas y minúsculas.
5. **`nombre_mayusculas(nombre)`**: Convierte un nombre completo a letras mayúsculas.

## Requisitos y Ejecución

* **Requisitos**: Python 3.8 o superior (no requiere librerías externas).
* **Ejecución**: Abre una terminal dentro de la carpeta `proyecto_utilidades/` y ejecuta:

```bash
python main.py
```

Para finalizar la ejecución del programa, escribe `salir`.
