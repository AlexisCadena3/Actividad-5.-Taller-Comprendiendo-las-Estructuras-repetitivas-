def calcular_promedio(notas):
    return sum(notas) / len(notas) if notas else 0


def contar_aprobados(notas, minimo=60):
    return len([nota for nota in notas if nota >= minimo])


def procesar_calificaciones(lista_notas):
    promedio = calcular_promedio(lista_notas)
    aprobados = contar_aprobados(lista_notas)
    reprobados = len(lista_notas) - aprobados
    return promedio, aprobados, reprobados
