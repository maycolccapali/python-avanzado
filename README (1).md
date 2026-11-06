
# Control de flujo

## Condicionales

### La sentencia if

La sentencia `if` permite ejecutar un bloque de codigo solo si se cumple una condicion. Es la base del control de flujo condicional en Python.

Sintaxis basica:

```python
if condicion:
    # bloque que se ejecuta si la condicion es verdadera
    instruccion1
    instruccion2
```

- La condicion es una expresion que se evalúa como `True` o `False`.
- El bloque de codigo debe estar indentado (con sangria de 4 espacios por convencion).

Variantes:

```python
# if con else
if condicion:
    print("Condicion verdadera")
else:
    print("Condicion falsa")

# if con elif (else if) encadenado
if a > b:
    print("a es mayor")
elif a < b:
    print("b es mayor")
else:
    print("a y b son iguales")
```

Operadores de comparacion: `==`, `!=`, `<`, `>`, `<=`, `>=`

Operadores logicos: `and`, `or`, `not`

Comprobar pertenencia: `in`, `not in`

## RepetitivasP


## Funciones

## Manejo de excepciones

## Clases y objetos
# python_intermedio

## las funciones anonimas  en python son llamadas .lamda. ,estas funciones tiene las siguientes propiedades
1. se escribe en una unica sentecia 
2. no tienne nombre (anonima)
3. su cuerpo conlleba un (return): implicito
4.puede recibir cualquier numero de parametro

la estructura para definir una funcion lambda ,es la siguiente:

1 escribir la paslabra reserbada lambda 
2 especificar la cantidad de parametros 
3 luego indicar los datos de retorno

{TIP} puesto que esta funcion es anonima para ejecutarla debemos  almacenar la funcion en una variable.


---python ---

 lambda a,b: a+b
 suma=lambda a,b: a+b
 suma(3,6)
