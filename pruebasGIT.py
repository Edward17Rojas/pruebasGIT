# Gestor de tareas simple

# Lista para guardar las tareas
tareas = []

def mostrar_menu():
    print("\n--- Gestor de Tareas ---")
    print("1. Agregar tarea")
    print("2. Mostrar tareas")
    print("3. Eliminar tarea")
    print("4. Salir")

def agregar_tarea():
    tarea = input("Escribe la nueva tarea: ")
    tareas.append(tarea)
    print("✅ Tarea agregada.")

def mostrar_tareas():
    if not tareas:
        print("No hay tareas registradas.")
    else:
        print("\nTus tareas:")
        for i, tarea in enumerate(tareas, start=1):
            print(f"{i}. {tarea}")

def eliminar_tarea():
    mostrar_tareas()
    try:
        num = int(input("Número de la tarea a eliminar: "))
        tareas.pop(num - 1)
        print("🗑️ Tarea eliminada.")
    except (ValueError, IndexError):
        print("Número inválido.")

# Bucle principal
while True:
    mostrar_menu()
    opcion = input("Elige una opción: ")

    if opcion == "1":
        agregar_tarea()
    elif opcion == "2":
        mostrar_tareas()
    elif opcion == "3":
        eliminar_tarea()
    elif opcion == "4":
        print("Saliendo del gestor...")
        break
    else:
        print("Opción no válida.")