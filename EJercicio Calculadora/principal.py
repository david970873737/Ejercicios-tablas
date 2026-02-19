from usuario import Usuario
from calculadora import Calculadora
from numero import Numero

nombre = input("Ingrese el nombre del usuario: ")
id = int(input("Ingrese el ID del usuario: "))
obj_usuario = Usuario(nombre, id)

obj_calculadora = Calculadora(obj_usuario)
obj_calculadora.set_txt_tabla("")

operacion = input("Ingrese la operación a realizar (suma, resta, multiplicacion, division): ")
obj_calculadora.set_tipo_operacion(operacion)

n1 = float(input("Ingrese el primer número: "))
n2 = float(input("Ingrese el segundo número: "))

numero1 =  Numero(n1)
numero2 = Numero(n2)

resultado  = obj_calculadora.hacer_operacion(numero1, numero2)
obj_calculadora.set_resultado(resultado)

print(f"El resultado de la {operacion} es: {resultado}")

obj_calculadora.guardar(obj_usuario)
obj_calculadora.mostrar_tabla()