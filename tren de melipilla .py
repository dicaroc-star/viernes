usuario = input("Ingrese Tipo de Usuario (Adulto, Estudiante, Adulto Mayor): ")
horario = input("Horario del Viaje (Normal, Punta): ")

usuario = usuario.lower()
horario = horario.lower()

if usuario == "adulto":
    if horario == "normal":
        tarifa = 700
    else:
        tarifa = 890

elif usuario == "estudiante":
    if horario == "normal":
        tarifa = 250
    else:
        tarifa = 350

elif usuario == "adulto mayor":
    if horario == "normal":
        tarifa = 300
    else:
        tarifa = 390

else:
    tarifa = 0
    print("Datos incorrectos")

print("La Tarifa a Pagar Sera de:", tarifa)
print("Gracias por Viajar con nosotros")