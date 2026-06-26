cantidad = int(input("¿Cuántas palabras desea ingresar? "))

palabras = []

for i in range(cantidad):
    palabra = input("Ingrese una palabra: ")
    palabras.append(palabra)

mas_larga = palabras[0]

for palabra in palabras:
    if len(palabra) > len(mas_larga):
        mas_larga = palabra

print("La palabra más larga es:", mas_larga)