"""Calcular el área de una figura compuesta por dos triángulos 
rectángulos y una semicircunferencia, usando la hipotenusa y el radio"""

import math
h = float(input("Hipotenusa: "))
r = float(input("Radio: "))

if h <= r:
    print("Error: Hipotenusa no puede ser menor que el radio")
else:
    area_Semicirculo = (r**2*math.pi)/2

    a = math.sqrt(h**2-r**2)
    area_Triangulo = ((2*r)*a)/2

    total_Area = area_Semicirculo + area_Triangulo

    print(f"La area total de la figura es {total_Area}")