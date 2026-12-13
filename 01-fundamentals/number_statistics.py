lista_numeros = []
suma_numeros = 0

while True:
    texto = input("Ingrese un número (0 para terminar): ")

    if texto == "":
        print("No hay ningún número. Intenta de nuevo.")
        continue 

    num = float(texto)

    if num != 0: 
        lista_numeros.append(num)

    else:
        break

for i in lista_numeros:
    suma_numeros += i

print(f"La cantidad de números ingresados fue: {len(lista_numeros)}")
print(f"La suma de los números ingresados fue: {suma_numeros}")

if len(lista_numeros) > 0:
    promedio = suma_numeros / len(lista_numeros)
    print(f"El promedio de la suma de los números fue: {promedio}")

