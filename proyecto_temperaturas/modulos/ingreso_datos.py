def capturar_temperaturas():
    datos = []
    print("Ingrese datos positivos (escriba 'fin' para terminar):")

    while True:
        entrada = input("Valor (o 'fin' para terminar): " )
        if entrada.lower() == "fin":
            break
        try:
            valor = float(entrada)
            if valor >= 0:
                datos.append(valor)
            else:
                print("ERROR: El valor debe ser positivo.")
        except ValueError:
            print("ERROR: Ingrese un número válido.")

    return datos
