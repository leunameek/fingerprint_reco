# Reconocimiento de Huellas Digitales

Este es un programita para reconocer de qué mano y qué dedo es una huella digital.

## ¿Qué hace?

Cuando le das una imagen de una huella, te dice si es de la mano izquierda o derecha, y cuál dedo: pulgar, índice, medio, anular o meñique. ¡Facilitoooo!

## ¿Cómo funciona?

Imagina que tienes una foto de una huella. Primero, la limpiamos un poquito con un filtro gaussiano (como un blur suave) para quitar ruido. Luego, usamos un filtro de Sobel para ver las líneas y bordes, porque las huellas tienen rayitas.

Después, aplicamos una wavelet de Haar, que descompone la imagen en pedacitos más pequeños para ver detalles. De cada parte, sacamos números como el promedio y la desviación estándar.

Con esos números (llamados "features"), comparamos con promedios que se calcularon antes de un montón de huellas del dataset. ¿Cuál promedio está más cerca? ¡Ese es el dedo y la mano!

## Archivos que hay

- `main.py`: El archivo principal que calcula promedios y abre la GUI.
- `utils.py`: Aquí están las funciones para los filtros y wavelets. Todo hecho a mano, sin librerías mágicas.
- `compute_averages.py`: Calcula los promedios de features de las huellas de ejemplo.
- `classify.py`: La función que clasifica una nueva huella.
- `gui.py`: Una ventanita con botones para cargar imágenes y ver el resultado.
- `test.py`: Prueba el algoritmo con unas huellas y ve qué tan bien lo hace.
- `averages.npy`: Los promedios guardados.

## ¿Cómo lo uso?

Simplemente corre `python3 main.py` y listo. Calcula los promedios automáticamente y abre la ventanita.

O si quieres por separado:
1. Primero, corre `python3 compute_averages.py` para calcular los promedios (solo una vez).
2. Luego, `python3 gui.py` para abrir la ventanita.
3. Elige el nivel de dificultad (fácil, medio, difícil, real) y carga una imagen o una de ejemplo.
4. ¡Verás la mano y el dedo!

Si quieres probar sin GUI, usa `python3 test.py`.

## Librerías que usamos

Solo numpy (para números), Pillow (para cargar imágenes) y tkinter (para la ventanita).