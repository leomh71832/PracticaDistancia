import math
x1=float(input("Ingrese las cordenadas de X1:"))
y1=float(input("Ingrese las cordenadas de Y1:"))
x2=float(input("Ingrese las cordenadas de X2:"))
y2=float(input("Ingrese las cordenadas de Y2:"))
x=0
print(f"({x1},{y1})")
print(f"({x2},{y2})")


AlCuadradoX = (x2 - x1)**2
AlCuadradoY = (y2 - y1)**2
suma_cuadrados = AlCuadradoX + AlCuadradoY
distancia = math.sqrt(suma_cuadrados)


print(f"La distancia entre ({x1}, {y1}) y ({x2}, {y2}) es: {distancia}")