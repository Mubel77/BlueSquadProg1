# Proyecto: Biblioteca

## ¿Cómo está armado?

Este proyecto está dividido en archivos para separar la lógica del problema:

- `calcularMulta.py`: es el programa principal, donde se ejecuta la actividad completa.
- `lista_multas.py`: contiene todo lo relacionado con listas y el análisis de multas de varios usuarios.
- `matrices_recaudacion.py`: contiene la parte de matrices, con la recaudación por sucursal y por día.
- `casos_prueba_multa.py`: sirve para verificar los resultados con casos de prueba.

## ¿Para qué sirve cada parte?

- El programa principal se encarga de pedir datos, calcular multas y mostrar resultados.
- La parte de listas ayuda a guardar y analizar varias multas juntas.
- La parte de matrices ayuda a representar la recaudación de 4 sucursales durante 7 días.
- La parte de pruebas valida que la lógica del cálculo sea correcta.

## ¿Cómo se ejecuta?

Desde la terminal, en la carpeta del proyecto:

```bash
python calcularMulta.py
```

Y para correr las pruebas:

```bash
python casos_prueba_multa.py
```

## Resumen

El proyecto está modularizado para que cada archivo tenga una tarea clara: un archivo para el programa principal, otro para listas, otro para matrices y otro para pruebas. De esa forma el código queda más ordenado y más fácil de entender.

## Actividad para el Portafolio

Este trabajo se realiza en grupo y consiste en analizar el problema de las multas y la recaudación de la biblioteca, resolverlo con Python y validar los resultados con casos de prueba.


## Cómo ver el programa en VS Code

1. Abrir la carpeta `BlueSquadProgrmacionUno` en VS Code.
2. Seleccionar el archivo `calcularMulta.py`.
3. Ejecutar con el botón Run Python File o desde la terminal.
4. Para las pruebas, abrir `casos_prueba_multa.py` y ejecutarlo.

---


