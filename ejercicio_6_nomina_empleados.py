def calcular_nomina(horas, valor_hora, hijos):
    """Calcula el salario, la retención y el subsidio de un empleado."""
    salario_devengado = horas * valor_hora
    porcentaje_retencion = 0
    
    if salario_devengado < 300000:
        if hijos > 6:
            porcentaje_retencion = 0
        else:
            porcentaje_retencion = (6 - hijos) / 2
    else:
        if hijos < 3:
            porcentaje_retencion = 3
        else:
            porcentaje_retencion = 10 / hijos
            
    dinero_retencion = salario_devengado * (porcentaje_retencion / 100)
    subsidio = hijos * 1200
    total_pagar = (salario_devengado - dinero_retencion) + subsidio
    
    return salario_devengado, porcentaje_retencion, dinero_retencion, subsidio, total_pagar

def mostrar_recibo(salario, porcentaje_ret, valor_ret, subsidio, total_pagar):
    """Imprime el recibo de pago del empleado en pantalla."""
    print("")
    print("========= RECIBO DE PAGO =========")
    print("Salario devengado:   $", round(salario, 2))
    print("Descuento retenido:   ", round(porcentaje_ret, 2), "%")
    print("Valor de retención:  $-", round(valor_ret, 2))
    print("Subsidio familiar:   $+", round(subsidio, 2))
    print("----------------------------------")
    print("TOTAL A PAGAR:       $", round(total_pagar, 2))
    print("==================================")

def principal():
    """Controla el ingreso de datos y la ejecución del sistema de nómina."""
    print("SISTEMA DE NÓMINA DE EMPLEADOS")
    print("Nota: El sistema se repetirá para cada empleado nuevo.")
    
    opcion = "s"
    
    while opcion == "s":
        try:
            print("\nPor favor, ingrese los datos del trabajador:")
            horas_texto = input("1. Número de horas trabajadas al mes: ")
            horas = float(horas_texto)
            
            valor_hora_texto = input("2. Salario por hora ($): ")
            valor_hora = float(valor_hora_texto)
            
            hijos_texto = input("3. Número de hijos: ")
            hijos = int(hijos_texto)
            
            if horas >= 0 and valor_hora >= 0 and hijos >= 0:
                salario, porc_ret, val_ret, sub, total = calcular_nomina(horas, valor_hora, hijos)
                mostrar_recibo(salario, porc_ret, val_ret, sub, total)
            else:
                print("Error: Se detectó un valor negativo no válido. Intente nuevamente.")
                
        except ValueError:
            print("Error: Entrada incorrecta. Ingrese exclusivamente números.")
            
        print("\n¿Desea ingresar la información de otro empleado?")
        opcion = input("Escriba 's' para confirmar, u otra letra para apagar el sistema: ")
        
    print("\nPrograma de nómina finalizado exitosamente. ¡Hasta pronto!")

if __name__ == "__main__":
    principal()
