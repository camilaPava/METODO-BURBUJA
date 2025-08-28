def bubble_sort(lista):
    # n guarda la longitud (cantidad de elementos) de la lista
    n = len(lista)

    # Primer bucle: recorre toda la lista n veces
    for i in range(n):
        # Segundo bucle: recorre desde el inicio hasta la parte no ordenada
        # Cada vez recorremos menos elementos porque los últimos ya van quedando ordenados
        for j in range(0, n-i-1):

            # Extraemos la parte numérica (todo menos el último carácter)
            num_primero = int(lista[j][:-1])
            num_siguiente = int(lista[j+1][:-1])

            # Extraemos la parte de la letra 
            # Ejemplo: "10C" -> "C"
            letra_primero = lista[j][-1]
            letra_siguiente = lista[j+1][-1]

            # Esto mueve los números grandes hacia el final de la lista
            if num_primero > num_siguiente:
                lista[j], lista[j+1] = lista[j+1], lista[j]

            # Si los números son iguales, entonces comparamos las letras
            # Ejemplo: "5C" vs "5D" → como C < D, "5C" se queda antes
            elif num_primero == num_siguiente and letra_primero > letra_siguiente:
                lista[j], lista[j+1] = lista[j+1], lista[j]

  
    return lista


mi_lista = ["7D", "2C", "10T", "5P", "11C", "3P", "8T", "1D", "6C", "9T", "13D", "4T",
            "12C", "2T", "1C", "7P", "9C", "6T", "11P", "8C", "10P", "4C", "12D", "3C",
            "13C", "7T", "5D", "2P", "11D", "6D", "9P", "10C", "8D", "12T", "3D", "4P",
            "1T", "5C", "13T", "6P", "9D", "4D", "11T", "1P", "7C", "2D", "10D", "8P",
            "5T", "12P", "13P", "3T"]

# Imprimimos la lista original antes de ordenar
print(f"Lista original: {mi_lista}")

# Llamamos a la función bubble_sort y guardamos el resultado
lista_ordenada = bubble_sort(mi_lista)

# Imprimimos la lista ya ordenada
print(f"Lista ordenada con Bubble Sort: {lista_ordenada}")

#organizamos por palos

matriz = [
    [carta for carta in lista_ordenada if carta.endswith("D")],  # Diamantes
    [carta for carta in lista_ordenada if carta.endswith("T")],  # Tréboles
    [carta for carta in lista_ordenada if carta.endswith("C")],  # Corazones
    [carta for carta in lista_ordenada if carta.endswith("P")]   # Picas
]

# Imprimimos la matriz organizada
print("\nMatriz organizada por palos:")
for fila in matriz:
    print(fila)