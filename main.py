"""Programa principal que importa y utiliza el módulo utilidades."""

import utilidades


def main():
    """Ejecuta el ciclo principal del programa."""
    print("=== SISTEMA DE UTILIDADES EN PYTHON ===")
    print("Escribe 'salir' en cualquier momento para terminar.\n")

    while True:
        # 1. Solicitar fecha
        fecha = input("1. Ingresa una fecha (YYYY-MM-DD) o 'salir': ").strip()
        if fecha.lower() == "salir":
            break

        # 2. Solicitar dos cadenas
        cad1 = input("2a. Ingresa la primera cadena: ")
        if cad1.lower().strip() == "salir":
            break
        cad2 = input("2b. Ingresa la segunda cadena: ")
        if cad2.lower().strip() == "salir":
            break

        # 3. Solicitar texto y palabra a buscar
        texto = input("3a. Ingresa un texto o párrafo: ")
        if texto.lower().strip() == "salir":
            break
        palabra = input("3b. Ingresa la palabra que deseas contar en el texto: ")
        if palabra.lower().strip() == "salir":
            break

        # 4. Solicitar nombre completo
        nombre = input("4. Ingresa un nombre completo: ")
        if nombre.lower().strip() == "salir":
            break

        print("\n" + "=" * 45)
        print("RESULTADOS PROCESADOS")
        print("=" * 45)

        # Ejecutar funciones de fechas
        try:
            sem_despues = utilidades.fecha_semana_despues(fecha)
            mes_antes = utilidades.fecha_mes_antes(fecha)
            print(f"• Fecha ingresada:       {fecha}")
            print(f"• Una semana después:    {sem_despues}")
            print(f"• Un mes antes:          {mes_antes}")
        except ValueError:
            print(f"• Error en fecha: '{fecha}' no cumple el formato YYYY-MM-DD.")

        # Ejecutar comparación de cadenas
        misma_long, iguales, iguales_sin_mayus = utilidades.comparar_cadenas(cad1, cad2)
        print(f"• Comparación ('{cad1}' vs '{cad2}'):")
        print(f"   - Tupla resultado:    {(misma_long, iguales, iguales_sin_mayus)}")
        print(f"   - Misma longitud:     {'Sí' if misma_long else 'No'}")
        print(f"   - Exactamente iguales:{'Sí' if iguales else 'No'}")
        print(f"   - Iguales sin mayús.: {'Sí' if iguales_sin_mayus else 'No'}")

        # Ejecutar conteo de palabra
        total_apariciones = utilidades.contar_palabra(texto, palabra)
        print(f"• Conteo de palabra:     '{palabra}' aparece {total_apariciones} vez/veces.")

        # Ejecutar conversión a mayúsculas
        nombre_mayus = utilidades.nombre_mayusculas(nombre)
        print(f"• Nombre en mayúsculas:  {nombre_mayus}")
        print("=" * 45 + "\n")

    print("\nPrograma finalizado. ¡Hasta luego😎!")


if __name__ == "__main__":
    main()
