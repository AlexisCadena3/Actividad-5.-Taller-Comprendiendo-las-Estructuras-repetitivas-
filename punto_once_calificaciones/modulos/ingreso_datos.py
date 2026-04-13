def capturar_calificaciones(n):
    notas = []  # Lista para almacenar las notas de los N estudiantes
    print(f"Ingreso de {n} calificaciones:")
    for i in range(1, n + 1):
        nota = float(input(f"Calificación estudiante {i}: "))
        notas.append(nota)
    return notas
