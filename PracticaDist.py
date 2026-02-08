import os, math

os.system("cls")

print("|-------------------------Practica Distancia------------------------|")

print("Ingrese las coordenadas del primer punto:")
x1 = int(input("\nx: "))
y1 = int(input("y: "))

print("\nPunto uno: ({},{})".format(x1,y1))

print("\nIngrese las coordenadas del segundo punto:")
x2 = int(input("\nx: "))
y2 = int(input("y: "))

print("\nPunto dos: ({},{})".format(x2,y2))

rx = x1 - x2
cx = rx ** 2

ry = y1 - y2
cy = ry ** 2

suma = cx + cy

d = math.sqrt(suma)

print("La distancia entre el punto uno ({},{}) y el punto dos ({},{}) es de: {}".format(x1,y1,x2,y2,d))