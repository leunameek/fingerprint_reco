import numpy as np

def gaussian_kernel(size, sigma):
    """Genera el kernel gaussiano."""
    ax = np.linspace(-(size - 1) / 2., (size - 1) / 2., size)
    xx, yy = np.meshgrid(ax, ax)
    kernel = np.exp(-0.5 * (np.square(xx) + np.square(yy)) / np.square(sigma))
    return kernel / np.sum(kernel)

def sobel_x():
    """Kernel de Sobel para dirección x."""
    return np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])

def sobel_y():
    """Kernel de Sobel para dirección y."""
    return np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])

def convolve2d(imagen, kernel, modo='same'):
    """Convolución 2D."""
    return np.convolve(imagen.flatten(), kernel.flatten(), mode=modo).reshape(imagen.shape)

def convolve2d_manual(imagen, kernel):
    """Convolución 2D manual."""
    kernel = np.flipud(np.fliplr(kernel))

    ki, kj = kernel.shape
    ii, ij = imagen.shape
    padded = np.pad(imagen, ((ki//2, ki//2), (kj//2, kj//2)), mode='constant')
    resultado = np.zeros_like(imagen)
    for i in range(ii):
        for j in range(ij):
            resultado[i,j] = np.sum(padded[i:i+ki, j:j+kj] * kernel)
    return resultado

def aplicar_filtro(imagen, kernel):
    """Aplica filtro usando convolución."""
    return convolve2d_manual(imagen, kernel)

def descomposicion_wavelet_haar(imagen, niveles=1):
    """Descomposición wavelet de Haar."""
    coeffs = []
    actual = imagen.astype(float)
    for _ in range(niveles):
        h, w = actual.shape
        if h % 2 != 0 or w % 2 != 0:
            actual = np.pad(actual, ((0, h%2), (0, w%2)), mode='constant')
            h, w = actual.shape
        # Pasa bajas horizontal
        baja_h = (actual[:, ::2] + actual[:, 1::2]) / np.sqrt(2)
        alta_h = (actual[:, ::2] - actual[:, 1::2]) / np.sqrt(2)
        # Pasa bajas vertical en baja_h
        bb = (baja_h[::2, :] + baja_h[1::2, :]) / np.sqrt(2)
        ba = (baja_h[::2, :] - baja_h[1::2, :]) / np.sqrt(2)
        # Pasa altas vertical en alta_h
        ab = (alta_h[::2, :] + alta_h[1::2, :]) / np.sqrt(2)
        aa = (alta_h[::2, :] - alta_h[1::2, :]) / np.sqrt(2)
        coeffs.append((bb, ba, ab, aa))
        actual = bb
    return coeffs

def calcular_estadisticas(arr):
    """Calcula media, desviación estándar."""
    media = np.mean(arr)
    desv = np.std(arr)
    return media, desv

def extraer_caracteristicas(imagen):
    """Extrae características de la imagen."""
    # Normalizar a 0-1
    imagen = imagen.astype(float) / 255.0
    caracteristicas = []

    # Filtro gaussiano
    gauss = gaussian_kernel(5, 1.0)
    gauss_img = aplicar_filtro(imagen, gauss)
    caracteristicas.extend(calcular_estadisticas(gauss_img))

    # Sobel x
    sobelx_img = aplicar_filtro(imagen, sobel_x())
    caracteristicas.extend(calcular_estadisticas(sobelx_img))

    # Sobel y
    sobely_img = aplicar_filtro(imagen, sobel_y())
    caracteristicas.extend(calcular_estadisticas(sobely_img))

    # Wavelet Haar nivel 1
    coeffs = descomposicion_wavelet_haar(imagen, 1)
    bb, ba, ab, aa = coeffs[0]
    for c in [bb, ba, ab, aa]:
        caracteristicas.extend(calcular_estadisticas(c))

    return np.array(caracteristicas)