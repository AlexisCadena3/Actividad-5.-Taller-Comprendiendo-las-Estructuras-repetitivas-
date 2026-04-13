from modulos.ingreso_datos import capturar_calificaciones
from modulos.calculos_notas import procesar_calificaciones

def main():
    print("--- ANÁLISIS DE CALIFICACIONES ---")
    try:
        n = int(input("Ingrese la cantidad de estudiantes (N): "))
        if n <= 0:
            print("La cantidad debe ser mayor a cero.")
            return

        # Paso 1: Obtener las notas
        todas_las_notas = capturar_calificaciones(n)
        
        # Paso 2: Realizar cálculos de promedio y estados
        prom, aprobo, reprobo = procesar_calificaciones(todas_las_notas)
        
        # Paso 3: Mostrar resultados de las partes A y B
        print("\n" + "="*30)
        print(f"Calificación promedio: {prom:.2f}")
        print(f"Estudiantes aprobados: {aprobo}")
        print(f"Estudiantes reprobados: {reprobo}")
        print("="*30)
        
    except ValueError:
        print("Error: Por favor ingrese números válidos.")

if __name__ == "__main__":
    main()
