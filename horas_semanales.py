# ---------------------------------------------------
# Universidad Nacional Abierta y a Distancia (UNAD)
# Programa: Ingenieria de Sistemas 
# Materia: Fundamentos de Programacion 
# Estudiante: Sharon Valentina Leon Moreno 
# Tema: Control de horas semanales de recursos
# Fecha: 2026
# ---------------------------------------------------

# Matriz con los recursos y horas trabajadas
recursos = [
    ["Ana", 8, 8, 9, 8, 9],
    ["Luis", 7, 8, 8, 7, 8],
    ["Carlos", 10, 9, 9, 8, 9],
    ["Marta", 8, 8, 8, 8, 8]
]

# Función para calcular horas y clasificación
def calcular_horas(datos):
    nombre = datos[0]
    horas = datos[1:]

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total, clasificacion

# Mostrar resultados
print("REPORTE SEMANAL DE HORAS\n")

for recurso in recursos:
    nombre, total, clasificacion = calcular_horas(recurso)

    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("--------------------------")