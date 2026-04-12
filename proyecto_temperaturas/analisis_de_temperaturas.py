# Importamos solo los módulos desarrollados hasta ahora
from modulos.ingreso_datos import capturar_temperaturas
from modulos.promedios import calcular_promedio

def main():
    # Paso 1: Llamar a la función de ingreso (Viñeta 1)
    datos = capturar_temperaturas()
    
    # Paso 2: Calcular el promedio mensual (Viñeta 2)
    prom = calcular_promedio(datos)
    
    # Paso 3: Mostrar el resultado solicitado
    print("\n" + "="*35)
    print("ANÁLISIS DE TEMPERATURAS")
    print(f"El promedio mensual es: {prom:.2f}°C")
    print("="*35)

if __name__ == "__main__":
    main() # Punto de entrada del programa