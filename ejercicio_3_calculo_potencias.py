def calcular_potencias(numero):
    """Calcula la raíz cuadrada, el cuadrado y el cubo de un número."""
    raiz = numero ** 0.5
    cuadrado = numero ** 2
    cubo = numero ** 3
    
    return raiz, cuadrado, cubo

def mostrar_resultados(numero, raiz, cuadrado, cubo):
    """Imprime los resultados numéricos en pantalla."""
    print("")
    print("--- Resultados para el número", numero, "---")
    print("Raíz cuadrada:", round(raiz, 4))
    print("Cuadrado:", cuadrado)
    print("Cubo:", cubo)
    print("---------------------------------------")

def principal():
    """Controla la ejecución del algoritmo y la interacción con el usuario."""
    print("BIENVENIDO AL CÁLCULO DE POTENCIAS")
    
    opcion = "s"
    
    while opcion == "s":
        try:
            texto_ingresado = input("\nIngrese un número entero positivo: ")
            numero = int(texto_ingresado)
            
            if numero > 0:
                raiz, cuadrado, cubo = calcular_potencias(numero)
                mostrar_resultados(numero, raiz, cuadrado, cubo)
            else:
                print("Error: El número debe ser mayor a cero.")
                
        except ValueError:
            print("Error: Entrada no válida. Introduzca solamente números.")
            
        print("\n¿Desea ingresar otro número?")
        opcion = input("Escriba 's' para sí, o cualquier otra tecla para salir: ")
        
    print("\nFinalizando el programa... ¡Hasta pronto!")

if __name__ == "__main__":
    principal()
