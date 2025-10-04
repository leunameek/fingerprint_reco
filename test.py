import numpy as np
from classify import clasificar_huella

x = np.load('dataset/x_easy.npz')['data']
y = np.load('dataset/y_easy.npy')

indices = np.random.choice(len(x), 10, replace=False)
correctas = 0
for idx in indices:
    img = x[idx].squeeze()
    mano_verdadera = 'Izquierda' if y[idx, 1] == 0 else 'Derecha'
    idx_dedo_verdadero = int(y[idx, 3])
    dedos = ['Pulgar', 'Índice', 'Medio', 'Anular', 'Meñique']
    dedo_verdadero = dedos[idx_dedo_verdadero]
    
    mano_pred, dedo_pred = clasificar_huella(img)
    
    print(f"Verdadero: {mano_verdadera} {dedo_verdadero}, Predicho: {mano_pred} {dedo_pred}")
    if mano_pred == mano_verdadera and dedo_pred == dedo_verdadero:
        correctas += 1

print(f"Precisión: {correctas/10 * 100}%")