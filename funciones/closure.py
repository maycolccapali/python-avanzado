crear una funcion que me permita ingresar nombre y apellido y que me retorne un mensaje con ambos datos

def creador (nombre:str):
    def apellido(ap:str):
        return["tu nombre es:(nombre) y tu apellido es (AP)"]
    return apellido

alumno1=creador("david")
print(alumno1{"goliat"})

## usando clousure crear una funcion  multiplicar que resiva por parametro el factor que devuelva una funcion  que permita multiplicar cualquier numero popr el factor

function multiplicar(factor) {
    return function(numero) {
        return numero * factor;
    };
}
const multiplicarPor2 = multiplicar(2);
const multiplicarPor5 = multiplicar(5);

console.log(multiplicarPor2(4));
console.log(multiplicarPor5(3));
console.log(multiplicarPor2(10));