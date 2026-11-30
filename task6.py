import numpy as np
pole = np.random.randint(0, 2, (10, 10))
def next_generation():
    padded_pole = np.pad(pole, pad_width=1)
    neighbors = sum(
        padded_pole[1 + i:1 + i + 10, 1 + j:1 + j + 10]
        for i in range(-1, 2)
        for j in range(-1, 2)
        if not i == j == 0
    )
    return (((pole == 0) & (neighbors == 3)) |
            ((pole == 1) & ((neighbors >= 2) & (neighbors <= 3))).astype(int))
for generation in range(20):
    print("Generation:", generation)
    print(pole)
    pole = next_generation()
