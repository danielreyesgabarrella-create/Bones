edad_usuari = int(input("Quants anys tens? "))

edad_minima = 18
edad_maxima = 100
edad_bool = (edad_usuari >= 18 and edad_usuari < 100)
print (edad_bool)

if edad_bool == True:
    print("Entra")
else:
    print("Marxa")