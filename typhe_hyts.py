Crear una función que cuyos parámetros serán un entero, una lista de enteros o flotantes y la función retornará una lista de enteros o flotantes

def multiplicar_lista(multiplicador: int, numeros: list[int | float]) -> list[int | float]:
    return [n * multiplicador for n in numeros]

# Ejemplo de uso:
print(multiplicar_lista(2, [1, 2.5, 3, 4.5]))
# Salida: [2, 5.0, 6, 9.0]