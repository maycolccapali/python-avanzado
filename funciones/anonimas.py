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

## documentacion 

python nos permite documentar una funcion con el objetivo de explicar mejor determinadas zonas de nuestro codigo, para eso usamos una cadena
 de texto despues de la definicion de una funcion, a esta cadena de texto se le conoce como "docstring" y esta delimitado por triples"""aqui el texto""".

...python...

## los docstring tambien nos permite explicar los parametros que recibe y los datos de salida

def resta(a,b):
 """
 a=a un numero entero
 b=numero entero
 en ambos casos a,b no deben recibir valores menores a 0.
 """
 return a,b 
...
> [warning] en el proceso tener en cuenta incluir a lo menos lo siguiente:
1. especificaciones y caracteristicas de los parametros incluyendo sus tipos 
2. restricciones de la funcion
3. el valor que retorna y sus caracteristicas
4. 