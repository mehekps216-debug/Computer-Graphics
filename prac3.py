import matplotlib.pyplot as plt

def dda(x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    steps = max(abs(dx), abs(dy))
    x_inc, y_inc = dx / steps, dy / steps
    x, y = x1, y1
    xs, ys = [], []

    for _ in range(steps + 1):
        xs.append(round(x))
        ys.append(round(y))
        x += x_inc
        y += y_inc

    plt.plot(xs, ys, "o-", color="blue")
    plt.grid(True)
    plt.show()

dda(2, 4, 3, 6)
