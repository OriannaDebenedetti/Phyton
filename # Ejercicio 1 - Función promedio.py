# Ejercicio 1 - Función promedio

def promedio(numeros):
    if len(numeros) == 0:
        return "No se puede calcular el promedio de una lista vacía"
    
    suma = sum(numeros)
    cantidad = len(numeros)
    resultado = suma / cantidad
    
    return resultado


lista = [10, 8, 6, 9, 7, 10]

print("El promedio es:", promedio(lista))