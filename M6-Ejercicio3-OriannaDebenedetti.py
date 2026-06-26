def mostrar_menu():
    print("\n--- Gestor de tareas ---")
    print("1. Agregar tarea")
    print("2. Eliminar tarea")
    print("3. Mostrar tareas")
    print("4. Salir")

def agregar_tarea(tareas):
    tarea = input("Ingrese el nombre de la tarea: ")
    tareas.append(tarea)
    print("Tarea agregada correctamente.")

def mostrar_tareas(tareas):
    if len(tareas) == 0:
        print("No hay tareas pendientes.")
    else:
        print("\nTareas pendientes:")
        for i in range(len(tareas)):
            print(i + 1, "-", tareas[i])

def eliminar_tarea(tareas):
    if len(tareas) == 0:
        print("No hay tareas para eliminar.")
    else:
        mostrar_tareas(tareas)
        try:
            indice = int(input("Ingrese el número de la tarea que desea eliminar: "))
            if indice >= 1 and indice <= len(tareas):
                tarea_eliminada = tareas.pop(indice - 1)
                print("Tarea eliminada:", tarea_eliminada)
            else:
                print("Número de tarea inválido.")
        except ValueError:
            print("Debe ingresar un número válido.")

def gestor_tareas():
    tareas = []
    opcion = ""

    while opcion != "4":
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_tarea(tareas)
        elif opcion == "2":
            eliminar_tarea(tareas)
        elif opcion == "3":
            mostrar_tareas(tareas)
        elif opcion == "4":
            print("Programa finalizado.")
        else:
            print("Opción inválida. Intente nuevamente.")

gestor_tareas()