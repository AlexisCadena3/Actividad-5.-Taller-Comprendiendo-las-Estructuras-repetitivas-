def calcular_suma_impares(n):
    """Calcula la suma de los números impares desde 1 hasta n."""
    suma = 0
    numero_actual = 1
    
    while numero_actual <= n:
        if numero_actual % 2 != 0:
            suma = suma + numero_actual
            
        numero_actual = numero_actual + 1
        
    return suma

def mostrar_resultado(n, total_suma):
    """Imprime el resultado calculado en pantalla."""
    print("")
    print("--- Resultado Final ---")
    print("Límite ingresado (N):", n)
    print("La suma de todos los impares hasta N es:", total_suma)
    print("-----------------------")

def principal():
    """Controla la ejecución principal del programa e interactúa con el usuario."""
    print("ALGORITMO: SUMA DE NÚMEROS IMPARES")
    
    opcion = "s"
    
    while opcion == "s":
        try:
            texto_ingresado = input("\nIngrese un número entero positivo (N): ")
            n = int(texto_ingresado)
            
            if n > 0:
                total_suma = calcular_suma_impares(n)
                mostrar_resultado(n, total_suma)
            else:
                print("Error: N debe ser mayor a cero.")
                
        except ValueError:
            print("Error: Caracter no válido. Ingrese solamente números.")
            
        print("\n¿Desea probar con otro número (N)?")
        opcion = input("Escriba 's' para sí, o cualquier otra tecla para salir: ")
        
    print("\nFinalizando el programa... ¡Hasta pronto!")

if __name__ == "__main__":
    principal()
