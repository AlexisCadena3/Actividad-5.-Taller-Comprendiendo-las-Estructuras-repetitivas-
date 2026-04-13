from punto_nueve_primos.modulos.verificacion import es_primo


def lista_primos_hasta(limite):
    """Viñeta 1 y 2: Lista de primos hasta un límite."""
    return [n for n in range(2, limite + 1) if es_primo(n)]


def sumar_primos(primos):
    """Viñeta 1 y 2: Suma de los números primos."""
    return sum(primos)
