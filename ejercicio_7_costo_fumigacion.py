def calcular_costo_fumigacion(tipo, hectareas):
    """Calcula el costo bruto, los descuentos y el costo final de la fumigación."""
    if tipo == 1:
        costo_hectarea = 10
    elif tipo == 2:
        costo_hectarea = 15
    elif tipo == 3:
        costo_hectarea = 20
    elif tipo == 4:
        costo_hectarea = 30
    else:
        return 0, 0, 0, 0
        
    costo_bruto = hectareas * costo_hectarea
    costo_con_descuento_area = costo_bruto
    descuento_area = 0
    
    if hectareas > 1000:
        descuento_area = costo_bruto * 0.05 
        costo_con_descuento_area = costo_bruto - descuento_area
        
    costo_final = costo_con_descuento_area
    descuento_exceso = 0
    
    if costo_con_descuento_area > 3000:
        cantidad_excedente = costo_con_descuento_area - 3000
        descuento_exceso = cantidad_excedente * 0.10
        costo_final = costo_con_descuento_area - descuento_exceso
        
    return costo_bruto, descuento_area, descuento_exceso, costo_final

def mostrar_factura(nombre, costo_bruto, descuento_area, descuento_exceso, costo_final):
    """Muestra el detalle de la factura procesada en pantalla."""
    print("")
    print("========= FACTURA DE FUMIGACIÓN =========")
    print("Granjero:            ", nombre)
    print("Costo inicial:       $", round(costo_bruto, 2))
    
    if descuento_area > 0:
        print("Descuento (>1000 ha): $-", round(descuento_area, 2))
        
    if descuento_exceso > 0:
        print("Descuento (>$3000):   $-", round(descuento_exceso, 2))
        
    print("-----------------------------------------")
    print("VALOR TOTAL A PAGAR: $", round(costo_final, 2))
    print("=========================================")

def principal():
    """Controla la interfaz interactiva para el registro y facturación."""
    print("SISTEMA DE CÁLCULO PARA FUMIGACIÓN DE COSECHAS")
    print("Nota: Este sistema se repite para cada granjero ingresado.")
    
    opcion = "s"
    
    while opcion == "s":
        try:
            print("\n--- Ingreso de Solicitud ---")
            nombre = input("Nombre del granjero: ")
            
            print("\nTipos de fumigación disponibles:")
            print("1. Malas hierbas ($10 por ha)")
            print("2. Langostas     ($15 por ha)")
            print("3. Gusanos       ($20 por ha)")
            print("4. Todas las anteriores ($30 por ha)")
            
            tipo_texto = input("\nIngrese el número del tipo de fumigación (1, 2, 3 o 4): ")
            tipo = int(tipo_texto)
            
            hectareas_texto = input("Ingrese la cantidad de hectáreas a fumigar: ")
            hectareas = float(hectareas_texto)
            
            if (tipo == 1 or tipo == 2 or tipo == 3 or tipo == 4) and hectareas > 0:
                costo_b, desc_a, desc_e, costo_f = calcular_costo_fumigacion(tipo, hectareas)
                mostrar_factura(nombre, costo_b, desc_a, desc_e, costo_f)
            else:
                print("\nError: El tipo debe ser 1, 2, 3 o 4. Las hectáreas deben ser mayores a cero.")
                
        except ValueError:
            print("\nError: Entrada no válida. Ingrese solamente caracteres numéricos.")
            
        print("\n¿Desea ingresar los datos de otro granjero?")
        opcion = input("Escriba 's' para sí, o cualquier otra tecla para salir: ")
        
    print("\nSaliendo del sistema de fumigaciones. ¡Hasta pronto!")

if __name__ == "__main__":
    principal()
