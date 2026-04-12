def decimal_a_base(numero, base):
    """
    Convierte un número decimal a otra base.
    Retorna el número convertido como string.
    """

    # Dígitos para bases hasta 16
    digitos = "0123456789ABCDEF"

    # Caso especial: si es 0
    if numero == 0:
        return "0"

    resultado = ""
    n = numero

    # CICLO: Divisiones sucesivas
    while n > 0:
        residuo = n % base  # Residuo de la división
        resultado = digitos[residuo] + resultado  # Agregar dígito al inicio
        n = n // base  # División entera

    return resultado


print("CONVERSIÓN DE DECIMAL A OTRA BASE")

# ENTRADA: Número decimal

while True:
    try:
        numero = int(input("Ingrese número decimal: "))
        if numero >= 0:
            break
        else:
            print("ERROR: Ingrese un número positivo")
    except ValueError:
        print("ERROR: Ingrese un número entero válido")

# ENTRADA: Base de destino

print("\nBases disponibles:")
print("  2  = Binario")
print("  8  = Octal")
print("  16 = Hexadecimal")
print("  Otro = Cualquier base (2-16)")

while True:
    try:
        base = int(input("\nIngrese base de destino (2-16): "))
        if 2 <= base <= 16:
            break
        else:
            print("ERROR: Base debe estar entre 2 y 16")
    except ValueError:
        print("ERROR: Ingrese un número entero")

# CONVERSIÓN Y RESULTADO

resultado = decimal_a_base(numero, base)

print("RESULTADO")
print(f"Decimal: {numero}")
print(f"Base: {base}")
print(f"Convertido: {resultado}")
