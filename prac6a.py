import numpy as np
import matplotlib.pyplot as plt

screen = np.array([
    [1,0,0,0,0,0,0,1],
    [1,1,0,0,0,0,1,1],
    [1,0,1,0,0,1,0,1],
    [1,0,0,1,1,0,0,1],
    [1,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,1]
])

def flood_fill(x, y, old, new):
    if old == new:
        return
    h, w = screen.shape
    if x < 0 or y < 0 or x >= w or y >= h:
        return
    if screen[y, x] != old:
        return
    screen[y, x] = new
    flood_fill(x+1, y, old, new)
    flood_fill(x-1, y, old, new)
    flood_fill(x, y+1, old, new)
    flood_fill(x, y-1, old, new)

flood_fill(0, 0, 0, 2)

plt.title("Mehek Sawant")
plt.imshow(screen)
plt.show()
