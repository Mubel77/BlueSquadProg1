def cargar_multas_usuarios(cantidad=10):
    """Carga una lista con las multas de varios usuarios."""
    from calcularMulta import calcular_multa, mostrar_resultado, solicitar_dias_validos, solicitar_reserva
    # importa las funciones necesarias para calcular la multa, mostrar el resultado y 
    # solicitar datos válidos
    multas = [] #lista que almacenará los importes de las multas

    for i in range(cantidad):#recorre la cantidad de usuarios
        print()
        print(f"Usuario {i + 1}")
        dias = solicitar_dias_validos("Días de atraso: ")
        reservado = solicitar_reserva("¿El libro estaba reservado? S/N: ")

        importe = calcular_multa(dias, reservado)
        multas.append(importe)
        mostrar_resultado(f"Usuario {i + 1}", importe)

    return multas #devuelve la lista de multas cargadas


def mostrar_multas(lista_multas):
    """Muestra todos los importes almacenados."""
    for i in range(len(lista_multas)): #recorre la lista de multas
        print(f"Multa {i + 1}: ${lista_multas[i]}")


def mayor_multa(lista_multas):
    """Retorna la multa de mayor importe."""
    mayor = lista_multas[0]
    for importe in lista_multas[1:]: #recorre la lista de multas desde el segundo elemento
        if importe > mayor:
            mayor = importe
    return mayor #devuelve la multa de mayor importe


def promedio_multas(lista_multas):
    """Calcula y retorna el importe promedio."""
    if not lista_multas: #si la lista está vacía, retorna 0
        return 0
    return sum(lista_multas) / len(lista_multas) #devuelve el promedio de las multas


def contar_mayores(lista_multas, limite):
    """Cuenta cuántas multas superan un límite recibido como parámetro."""
    contador = 0
    for importe in lista_multas: #recorre la lista de multas
        if importe > limite:
            contador += 1
    return contador #devuelve la cantidad de multas que superan el límite


def contar_sin_multa(lista_multas):
    """Informa cuántos usuarios no recibieron multa."""
    contador = 0
    for importe in lista_multas: #recorre la lista de multas
        if importe == 0:
            contador += 1
    return contador #devuelve la cantidad de usuarios sin multa