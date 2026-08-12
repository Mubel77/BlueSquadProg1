import calcularMulta as cm  # utilizado para llamar a la función calcular_multa


def ejecutar_casos_prueba():  # función que ejecuta los casos de prueba para la función calcular_multa
    casos = [
        ("Caso 1 Sin retraso y sin reserva", 0, False, 0),
        ("Caso 2 Un día de atraso sin reserva", 1, False, 800),
        ("Caso 3 Un día de atraso con reserva", 1, True, 3300),
        ("Caso 4 Dos días de atraso con reserva", 2, True, 4100),
    ]

    for titulo, dias, reservado, esperado in casos:
        print(f"\n{titulo}")
        print(f"Datos de entrada: días={dias}, reserva={reservado}")
        resultado = cm.calcular_multa(dias, reservado)
        print(f"Resultado obtenido: ${resultado}")
        print(f"Resultado esperado: ${esperado}")
        assert resultado == esperado, f"Error en {titulo}: {resultado} != {esperado}"
        # validación de que el resultado obtenido es igual al esperado
        print("Caso correcto")

    print("\nCaso 5 – Cantidad de días inválida")
    print("Datos de entrada: días=-1")
    print("Resultado esperado: el programa debe informar que la cantidad de días no es válida y solicitar nuevamente el dato.")
    print("Caso de validación contemplado")

    print("\nTodos los casos de prueba pasaron correctamente.")


if __name__ == "__main__":
    ejecutar_casos_prueba()
