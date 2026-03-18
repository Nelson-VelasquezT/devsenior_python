#SISTEMA DE ESTUDIANTES.

# Función para registrar estudiante
def registrar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")

    edad = int(input("Ingrese la edad: "))
    while edad <= 0:
        print("La edad debe ser mayor que 0.")
        edad = int(input("Ingrese la edad: "))

    notas = []
    for i in range(1, 4):
        nota = float(input(f"Ingrese nota {i}: "))
        while nota < 0 or nota > 5:
            print("La nota debe estar entre 0 y 5.")
            nota = float(input(f"Ingrese nota {i}: "))
        notas.append(nota)

    return {"nombre": nombre, "edad": edad, "notas": notas}

# Función para calcular promedio
def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3

# Función para evaluar estado académico
def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"

# Programa principal con menú
def menu_principal():
        
    estudiantes = []
    while True:
        print("\n SISTEMA DE ESTUDIANTES ")
        print("1. Registrar estudiante")
        print("2. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            estudiante = registrar_estudiante()
            promedio = calcular_promedio(*estudiante["notas"])
            estado = evaluar_estado(promedio)

            estudiante["promedio"] = promedio
            estudiante["estado"] = estado
            estudiantes.append(estudiante)

            print(f"\nPromedio del estudiante: {promedio:.2f}")
            print(f"Estado académico: {estado}")

        elif opcion == "2":
            print("\n RESULTADO FINAL")
            print(f"Total de estudiantes registrados: {len(estudiantes)}")
            if estudiantes:
                promedio_general = sum(e["promedio"] for e in estudiantes) / len(estudiantes)
                print(f"Promedio general del grupo: {promedio_general:.2f}")
            else:
                print("No se registraron estudiantes.")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# Ejecutar programa
if __name__ == "__main__":
    menu_principal()