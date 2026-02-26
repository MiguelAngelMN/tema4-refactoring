# ==============================================================================
# Programa: Gestión de Notas
# Autor: Miguel Ángel
# Fecha: 26/02/2026
# ==============================================================================

def calcular_media(n1, n2, n3):
    """Calcula la media aritmética de tres notas."""
    return (n1 + n2 + n3) / 3

def mostrar_calificacion_cualitativa(media):
    """Imprime el rango de la nota según el valor de la media."""
    # Usamos elif para que sea más eficiente que el código original
    if media >= 9:
        print("Sobresaliente")
    elif media >= 7:
        print("Notable")
    elif media >= 5:
        print("Aprobado")
    else:
        print("Suspenso")

def mostrar_boletin(nombre, a, b, c):
    """Muestra los datos del alumno y sus notas con el formato original."""
    print("Alumno: " + nombre)
    print("Nota 1: " + str(a))
    print("Nota 2: " + str(b))
    print("Nota 3: " + str(c))
    
    media = calcular_media(a, b, c)
    print("Media: " + str(media))
    
    # Llamamos a la lógica de los rangos (Sobresaliente, Notable, etc.)
    mostrar_calificacion_cualitativa(media)
    print("----------------------")

def main():
    """Ejecución principal del programa con los datos de la práctica."""
    mostrar_boletin("Ana García", 8, 7, 9)
    mostrar_boletin("Luis Pérez", 4, 5, 3)
    mostrar_boletin("Marta Gómez", 6, 7, 5)

if __name__ == "__main__":
    main()