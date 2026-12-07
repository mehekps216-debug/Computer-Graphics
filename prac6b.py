import matplotlib.pyplot as plt
import numpy as np

screen = np.array([
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1]
])

def boundary_fill(x, y):
    if screen[y, x] == 0:
        screen[y, x] = 2
        boundary_fill(x + 1, y)
        boundary_fill(x - 1, y)
        boundary_fill(x, y + 1)
        boundary_fill(x, y - 1)

boundary_fill(2, 2)

plt.title("Mehek Sawant")
plt.imshow(screen)
plt.show()
