import numpy as np
from utils import extraer_caracteristicas

def clasificar_huella(imagen):
    """Clasifica mano y dedo de la imagen de huella."""
    promedios = np.load('averages.npy')
    
    feat = extraer_caracteristicas(imagen)
    
    distancias = np.linalg.norm(promedios - feat, axis=1)
    
    cls = np.argmin(distancias)
    
    idx_mano = cls // 5
    idx_dedo = cls % 5
    
    manos = ['Izquierda', 'Derecha']
    dedos = ['Pulgar', 'Índice', 'Medio', 'Anular', 'Meñique']
    
    mano = manos[idx_mano]
    dedo = dedos[idx_dedo]
    
    return mano, dedo