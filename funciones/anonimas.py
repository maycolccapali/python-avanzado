# haciendo uso de una lambda crear una funcion que me muestre  un mensaje personalizado

saludar = lambda nombre: f"¡Hola, {nombre}! Bienvenido a Python y VS Code."
print(saludar("maycol"))

# crear un funcion para calcular el area de un rectyangulo siendo  su formula base por altura
# Función lambda para calcular el área
calcular_area = lambda base, altura: base * altura
base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))
## print("el area del rectangulo es:",calcular_area(base,altura))

#verifique si un numero es par o no par
verificar = lambda numero: "Es PAR" if numero % 2 == 0 else "Es IMPAR"

numero = int(input("Ingrese un número: "))

print(verificar_numero(numero))