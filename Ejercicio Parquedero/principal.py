from usuario import Usuario
from carro import Carro
from parqueadero import Parqueadero

nombre = input("Ingrese el nombre del usuario: ")
id = int(input("Ingrese el id del usuario:"))
t_usuario = input("Ingrese el tipo de usuario: ")
obj_usuario = Usuario(nombre, id , t_usuario)

placa = input("Ingrese la placa del carro: ")
marca = input("Ingrese la marca del carro: ")
color = input("Ingrese el color del carro: ")
obj_carro = Carro(placa, marca, color )

obj_parqueadero = Parqueadero()

puesto = int(input("Ingrese el numero de puesto: "))
obj_parqueadero.set_puesto(puesto)
obj_parqueadero.registrar_Entrada(obj_usuario,obj_carro)
obj_parqueadero.guardar()

obj_parqueadero.mostrar_info()


registrar_salida = input("¿Desea ingresar la salida de un carro? (si/no) ")

if registrar_salida.lower() == "si":
    
    placa = input("ingrese la placa del carro para dar salida: ")
    
    obj_parqueadero.registrar_salida(placa)
    obj_parqueadero.guardar()

obj_parqueadero.mostrar_info() 
