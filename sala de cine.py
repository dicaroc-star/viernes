print("Bienvenido Al Cine")

usuario = input("Ingrese Nombre de Usuario: ")
clave = input("Ingrese Contraseña: ")

publico = input("Indique el tipo de publico (Normal, Estudiante, Adulto Mayor): ")
sala = input("Tipo de Sala (Normal, 3D, 4DX): ")
cantidad = int(input("Cantidad de Entradas: "))

publico = publico.lower()
sala = sala.lower()

if publico == "normal":
    if sala == "normal":
        precio = 5000
    elif sala == "3d":
        precio = 7000
    else:
        precio = 9000

elif publico == "estudiante":
    if sala == "normal":
        precio = 3500
    elif sala == "3d":
        precio = 5500
    else:
        precio = 7000

elif publico == "adulto mayor":
    if sala == "normal":
        precio = 3000
    elif sala == "3d":
        precio = 4500
    else:
        precio = 6000

else:
    precio = 0
    print("Tipo de publico incorrecto")

subtotal = precio * cantidad
iva = subtotal * 0.19
total = subtotal + iva

print("Sub Total: $", subtotal)
print("Iva: $", int(iva))
print("-" * 45)
print("Total: $", int(total))