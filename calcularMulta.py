from lista_multas import (
    cargar_multas_usuarios,
    contar_mayores,
    contar_sin_multa,
    mayor_multa,
    mostrar_multas,
    promedio_multas,
)# importa las funciones necesarias para cargar 
 # multas, contar mayores, contar sin multa, obtener la mayor multa, mostrar multas y 
 # calcular el promedio de multas
from matrices_recaudacion import (
    cargar_recaudacion,
    dia_mayor_recaudacion,
    recaudacion_general,
    total_por_dia,
    total_por_sucursal,
)
# importa las funciones necesarias para cargar recaudación, obtener el día con mayor recaudación, 
# calcular la recaudación general, obtener la recaudación total por día y por sucursal


def calcular_multa(dias_atraso, reservado):
    """Retorna el importe de la multa. reservado es un valor booleano."""
    multa = dias_atraso * 800
    if dias_atraso > 0 and reservado:
        multa += 2500
    return multa


def mostrar_resultado(nombre_usuario, importe):
    """Muestra el importe correspondiente a un usuario."""
    print(f"Usuario: {nombre_usuario} - Importe a pagar: ${importe}")


def solicitar_dias_validos(mensaje):
    """Solicita días de atraso y vuelve a pedir si el valor es inválido."""
    while True:
        dias = int(input(mensaje))

        if dias < 0:
            print("La cantidad de días no es válida. Ingrese un valor mayor o igual a 0.")
            continue
        return dias


def solicitar_reserva(mensaje):
    """Convierte la respuesta S/N en un valor booleano."""
    while True:
        respuesta = input(mensaje).strip().upper()
        if respuesta in ("S", "N"):
            return respuesta == "S"
        print("Respuesta inválida. Ingrese S o N.")


def main():
    """Programa principal que integra funciones, lista y matriz."""
    print("==== MULTAS DE BIBLIOTECA ====")
    multas = cargar_multas_usuarios(10)

    print()
    print("IMPORTES DE LAS MULTAS")
    mostrar_multas(multas)

    print()
    print(f"Mayor multa: ${mayor_multa(multas)}")
    print(f"Promedio: ${promedio_multas(multas):.2f}")

    limite = float(input("Ingrese un límite para comparar: "))
    print(f"Multas superiores al límite: {contar_mayores(multas, limite)}")
    print(f"Usuarios sin multa: {contar_sin_multa(multas)}")

    print()
    print("==== RECAUDACIÓN DE SUCURSALES ====")
    recaudacion = cargar_recaudacion()

    print()
    print("RECAUDACIÓN POR SUCURSAL")
    for i in range(len(total_por_sucursal(recaudacion))):
        total = total_por_sucursal(recaudacion)[i]
        print(f"Sucursal {i + 1}: ${total}")

    print()
    print("RECAUDACIÓN POR DÍA")
    for i in range(len(total_por_dia(recaudacion))):
        total = total_por_dia(recaudacion)[i]
        print(f"Día {i + 1}: ${total}")

    total_general = recaudacion_general(recaudacion)
    dia_mayor, importe_mayor = dia_mayor_recaudacion(recaudacion)

    print()
    print(f"RECAUDACIÓN GENERAL: ${total_general}")
    print(f"Día con mayor recaudación: {dia_mayor}")
    print(f"Importe máximo del día: ${importe_mayor}")


if __name__ == "__main__": # función principal que se ejecuta al correr el script directamente
    main()
    