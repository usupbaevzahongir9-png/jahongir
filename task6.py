
import numpy as np
import matplotlib.pyplot as plt
def create_pole():
    pole = np.random.randint(0, 2, (10, 10))
    return pole
def print_pole(pole):
    print(pole)
def count_neighbors(pole, i, j):
    sosedi = 0
    for di in range(-1, 2):
        for dj in range(-1, 2):
            if di == 0 and dj == 0:
                continue
            ni = i + di
            nj = j + dj
            if 0 <= ni < pole.shape[0] and 0 <= nj < pole.shape[1]:
                sosedi += pole[ni, nj]
    return sosedi
def next_generation(pole):
    new_pole = np.zeros_like(pole)
    for i in range(pole.shape[0]):
        for j in range(pole.shape[1]):
            sosedi = count_neighbors(pole, i, j)
            if pole[i, j] == 0 and sosedi == 3:
                cell = 1
            elif pole[i, j] == 1 and (sosedi < 2 or sosedi > 3):
                cell = 0
            else:
                cell = pole[i, j]
            new_pole[i, j] = cell
    return new_pole
pole = create_pole()
for i in range(20):
    print("Поколение:", i + 1)
    print_pole(pole)
    plt.imshow(pole, cmap="binary")
    plt.title("Поколение " + str(i + 1))
    plt.show()
    pole = next_generation(pole)
