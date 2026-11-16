# funciones en phyton
las funciones nos permite ordenar mejor el codigo y reutilizarlo cuando sea necesario.
```python
# ejemplo deseamos crear un programa en python que nos permite sumar dos numeros 
numero_uno:int=45
numero_dos:int=70
numero_tres:int=78
numero_cuatro:int=20
suma:int=numero_uno+numero_dos
suma_dos:int=numero_tres+numero_cuatro
print(suma)
print(suma_dos)
```
como hacemos reutilizable el ejercicio antereior y mas lejible.
para eso utilizaremos funciones.

la caracteristica es la siguiente :
1. debe comenzr con la palabra reservada
   'def'

2. debe tener un nombre que de a entender que realiza la funcion.
 
3. debera tener parametros y estos estaran encerrados en parentesis '()'
no todas las funciones resibiran parametros aun asi debera tener '()'

4. las funciones deberan retornar datos a traves de la palabra 'return'

```python

# crear un un programa que  me permita sumar dos numeros
def sumar (a,b):
    return a+b

 print(sumar(78,56))
 print(sumar(45,5))    
 ```  

 ## **simple**

 nos permite indicar que tipos de datos resivira una variable,parametro
 y el valor de retorno de una funcion
 para utilizarlos debemos indicar el tipo de dato despues del separador
 en el caso del valor de retorno usaremos     luego el tipo de dato  y finalmente el separador     
 iondica el inicio del bloque de codigo de la funcion

las ANOTACIONES DE TIPO son una herramienta que nos permiote
complementar la documentacion de nuestro codigo
**tenemos los siguientes**

int-numeros enteros
float- numero decimales
bool-datos boleanos
str-dato tipo texto
list- listas
tuple- tuplas
dict-diccionarios

## **compuestos**
existen casos domnxde necesitamos mas expresividad en la anotacion de tipos
¿que ocurre si queremos indicar una lista de cadenas o un conjunto de enteros?

list{str} listas de cadenas de texto
lista{int} lista de numeros enteros
dict{str,float} diccionario donde las claves son cadenas de texto y los valores flotantes/decimales.
## **multiples**

en este caso vamos a indicar q un detwerminado parametro puede ser de un tipo de otro tenemos que especificarlo usando el operador "/"
tuplie/dict - puede ser dato de tipo tupla o diccionario
list[str/int;float int]