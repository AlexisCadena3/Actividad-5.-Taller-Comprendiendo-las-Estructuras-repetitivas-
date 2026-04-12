def encontrar_maximo_minimo(datos):
    """
    Encuentra el valor máximo y mínimo en una lista de datos.
    Usa ciclos para recorrer la lista.
    """

    # Inicializar con el primer dato
    maximo = datos[0]
    minimo = datos[0]

    # Recorrer desde el segundo elemento
    for i in range(1, len(datos)):
        # ¿Es mayor que el máximo actual?
        if datos[i] > maximo:
            maximo = datos[i]

        # ¿Es menor que el mínimo actual?
        if datos[i] < minimo:
            minimo = datos[i]

    return maximo, minimo


print("SUMA DE VALORES MÁXIMO Y MÍNIMO")

# Pedir datos positivos

datos = []

print("Ingrese números positivos")
print("Escriba 'fin' para terminar")

while True:
    entrada = input(f"Dato {len(datos) + 1}: ")

    if entrada.lower() == "fin":
        if len(datos) < 1:
            print("\nERROR: Debe ingresar al menos 1 dato")
            continue
        else:
            break

    try:
        numero = float(entrada)

        if numero > 0:
            datos.append(numero)
        else:
            print("  ERROR: Debe ser positivo (> 0)")

    except ValueError:
        print("  ERROR: Ingrese un número válido")

# ENCONTRAR MÁXIMO, MÍNIMO Y SUMAR

print(f"\nDatos ingresados: {datos}")
print(f"Total: {len(datos)} datos")


# Llamar a la función con ciclo
maximo, minimo = encontrar_maximo_minimo(datos)

# Calcular suma
suma = maximo + minimo

print("CÁLCULO:")
print(f"Máximo valor: {maximo}")
print(f"Mínimo valor: {minimo}")
print("\n─────────────────")
print(f"Suma: {maximo} + {minimo} = {suma}")
print(f"\nSUMA (máximo + mínimo): {suma}")
