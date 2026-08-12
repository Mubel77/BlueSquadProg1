def cargar_recaudacion(filas=4, columnas=7): 
    #función que carga una matriz de recaudación con filas independientes
    """Carga una matriz de recaudación con filas independientes."""
    recaudacion = [[0 for columna in range(columnas)] for fila in range(filas)]

    for fila in range(filas): #recorre cada fila de la matriz
        print()
        print(f"Sucursal {fila + 1}")

        for columna in range(columnas): #recorre cada columna de la matriz
            valor = float(input(f"Día {columna + 1}: "))
            recaudacion[fila][columna] = valor

    return recaudacion #devuelve la matriz de recaudación cargada


def total_por_sucursal(recaudacion): #función que retorna la recaudación total de cada sucursal
    """Retorna la recaudación total de cada sucursal."""
    totales = []
    for fila in recaudacion:#recorre cada fila de la matriz
        totales.append(sum(fila))
    return totales #devuelve una lista con los totales de cada sucursal


def total_por_dia(recaudacion): #función que retorna la recaudación total de cada día
    """Retorna la recaudación total de cada día."""
    totales = []
    for columna in range(len(recaudacion[0])): #recorre cada columna de la matriz
        total_dia = 0
        for fila in range(len(recaudacion)): #recorre cada fila de la matriz
            total_dia += recaudacion[fila][columna]
        totales.append(total_dia)
    return totales #devuelve una lista con los totales de cada día


def recaudacion_general(recaudacion): # función que calcula la recaudación general total
    total = 0
    for fila in recaudacion: #recorre cada fila de la matriz
        total += sum(fila)
    return total #devuelve el total de la recaudación general


def dia_mayor_recaudacion(recaudacion): 
    #función que retorna el día con mayor recaudación total y su valor
    totales = total_por_dia(recaudacion)
    dia_mayor = 1 + totales.index(max(totales))
    return dia_mayor, max(totales) 
#devuelve el día con mayor recaudación y el valor de la recaudación de ese día