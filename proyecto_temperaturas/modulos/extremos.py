def obtener_extremos(datos):
    if not datos:
        return None, None
    return max(datos), min(datos)
