nombre = input("Bienvenido a FoodGood, indíqueme su nombre: ")

print("Seleccione un Combo:")
print("Combo              Normal      XL")
print("1-Big Gloton        6500       8900")
print("2-Tocomples Full    3000       4500")
print("3-Fajitas Taliban   2400       3200")
print("4-Papas US Love     1450       2400")

combo = int(input("Seleccione: "))
tamano = input("Normal o XL: ")
cantidad_combo = int(input("Cuantas: "))

tamano = tamano.lower()

if combo == 1:
    if tamano == "normal":
        precio_combo = 6500
    else:
        precio_combo = 8900

elif combo == 2:
    if tamano == "normal":
        precio_combo = 3000
    else:
        precio_combo = 4500

elif combo == 3:
    if tamano == "normal":
        precio_combo = 2400
    else:
        precio_combo = 3200

elif combo == 4:
    if tamano == "normal":
        precio_combo = 1450
    else:
        precio_combo = 2400

else:
    precio_combo = 0
    print("Combo incorrecto")

subtotal_combo = precio_combo * cantidad_combo

bebida = input("Desea Bebida: ")

subtotal_bebida = 0
cantidad_bebida = 0

if bebida.lower() == "s":
    print("1-Normal   $1200")
    print("2-Grande   $2300")
    print("3-XL       $3200")

    tipo_bebida = int(input("Seleccione: "))
    cantidad_bebida = int(input("Cuantas: "))

    if tipo_bebida == 1:
        precio_bebida = 1200
    elif tipo_bebida == 2:
        precio_bebida = 2300
    elif tipo_bebida == 3:
        precio_bebida = 3200
    else:
        precio_bebida = 0
        print("Bebida incorrecta")

    subtotal_bebida = precio_bebida * cantidad_bebida

cantidad_productos = cantidad_combo + cantidad_bebida
subtotal = subtotal_combo + subtotal_bebida
iva = subtotal * 0.19
total = subtotal + iva

print("Cantidad de Productos:", cantidad_productos)
print("Total: $", subtotal)
print("Iva: $", int(iva))
print("-" * 45)
print("Total: $", int(total))