import numpy as np
from utils import extraer_caracteristicas

x = np.load('dataset/x_easy.npz')['data']
y = np.load('dataset/y_easy.npy')

x = x.squeeze()  # (N, 90, 90)

tamaño_subconjunto = 100
indices = np.random.choice(len(x), tamaño_subconjunto, replace=False)
x = x[indices]
y = y[indices]

clases = y[:, 1] * 5 + y[:, 3]

num_clases = 10
promedios = np.zeros((num_clases, 14))
conteos = np.zeros(num_clases)

for i in range(len(x)):
    img = x[i]
    feat = extraer_caracteristicas(img)
    cls = int(clases[i])
    promedios[cls] += feat
    conteos[cls] += 1

for cls in range(num_clases):
    if conteos[cls] > 0:
        promedios[cls] /= conteos[cls]

np.save('averages.npy', promedios)
print("Promedios calculados y guardados.")