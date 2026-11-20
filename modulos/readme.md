# modularidad
la modularidad consiste en dividir un programa grandse en archivos pequeños y reutilizables llamados modulos cada modulo es simplemente yn archivo .py
**ventajas**
reutilizacion: escrives el codigo una ves y lo usas en muchos programas.
organizacion: cada uno tiene resposabilidad clave
mantenimiento: es mas facil encontrsar y corregir errores
trabajo en equipo: cada persona puede desarrollar su propio modulo.

## 1. crear modulo 
basta  con crear un archivo con la estenxion .py por ejemplo matematicas.py
## 2. importar modulo completo
 la manera de como reutilizar los modulos es haciendo de la palabra reservada import esto se debe declarar en el archivo donde reutlizaremos ciertas funciones o variables de un modulo.
 para importar un modulo usamos import
 nombre_archivo
 ```python
 def suma(a,b):
    return a+b
  def resta(a,b)
  return a-b
```
main.py
```python
import matematicas
##para hacer uso de las funciones tengo que acceder al archivo luego de acceder el archivo
```