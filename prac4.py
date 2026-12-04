import matplotlib.pyplot as plt

def bresenham(x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    p = 2 * dy - dx
    x, y, pts = x1, y1, [(x1, y1)]

    while x < x2:
        x += 1
        if p < 0:
            p += 2 * dy
        else:
            y += 1
            p += 2 * (dy - dx)
        pts.append((x, y))

    return pts

pts = bresenham(3, 2, 15, 5)
print(pts)
plt.plot(*zip(*pts), "o-", color="blue")
plt.grid(True)
plt.show()
