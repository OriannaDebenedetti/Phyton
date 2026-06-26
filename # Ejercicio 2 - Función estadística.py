# Ejercicio 3 - Programa aplicable a la vida real
# Este programa calcula el gasto total y el promedio de gastos de una semana.

def analizar_gastos(gastos):
    # Verificamos que la lista no esté vacía
    if len(gastos) == 0:
        print("No se ingresaron gastos")
        return
    
    # Calculamos la suma total de los gastos
    total = sum(gastos)
    
    # Calculamos la cantidad de días registrados
    cantidad = len(gastos)
    
    # Calculamos el promedio de gasto
    promedio = total / cantidad
    
    # Buscamos el gasto mayor
    mayor = max(gastos)
    
    # Buscamos el gasto menor
    menor = min(gastos)
    
    # Mostramos los resultados en pantalla
    print("Gastos ingresados:", gastos)
    print("Gasto total de la semana:", total)
    print("Cantidad de días registrados:", cantidad)
    print("Promedio de gasto por día:", promedio)
    print("Mayor gasto:", mayor)
    print("Menor gasto:", menor)


gastos_semana = [250, 300, 150, 500, 200, 350, 100]

analizar_gastos(gastos_semana)