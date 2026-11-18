#  ejercicio para map ()
## recuerde map sirve transformar todos los elementos
##ejercicio 1: tienes una lista de numeros y quieres obtener una
nueva lista con el cubo(elevado a 3 ) de cada numero.and

numeros:list[int]=[1,2,3,4]
nueva_lista =list (map(lambda e:e**3;numeros))
print(nueva_lista)
def cubo(e):
    return e**3
map(cubo;numeros)

# ejercicio para filter ()
##ejercicio 2 : tienees una lista de temperaturas (algunas bajo cero). filtra la lista para quedarte con las temperaturas pasitivas  (mayores de 0) 

temp: list[int|float]=[-2,10,0,-20,-1,-10,18,23.0]
nueva_temp=list(filter(lambda t:t>0))
print(f"las temperaturas mayores a cero son:{nueva_temp}")

#ejercicioi combinado map() y filter ()
# ejercicio combinando map() y filter()
## tienes una lista de numeros. Primero filtra para quedarte solo con
## los numeros pares. Luego usa, map para multiplicarlos por 10 los
## numeros pares.
num:list[int]=[2,3,4,6,7,9,11,12,15,17,18]
numeros_pares:list[int]=list(filter(lambda n:n%2==0,num))
print(numeros_pares)
por_diez:list[int]=list(map(lambda n:n*10,numeros_pares))
print(por_diez)

#refactorizacion: es una tecnica para mejor o hacer mas optimo el codigo


