import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
if str(root) not in sys.path:
    sys.path.insert(0, str(root))

from punto_nueve_primos.modulos.calculos_primos import lista_primos_hasta, sumar_primos

def main():
    print("--- CÁLCULO DE NÚMEROS PRIMOS ---")
    try:
        m = int(input("Ingresa un número entero positivo (M): "))
        if m < 0:
            print("Por favor, ingresa un número positivo.")
            return
            
        primos = lista_primos_hasta(m)
        suma = sumar_primos(primos)
        
        print(f"\nNúmeros primos encontrados: {primos}")
        print(f"La suma total es: {suma}")
    except ValueError:
        print("Entrada inválida. Debe ser un número entero.")

if __name__ == "__main__":
    main()