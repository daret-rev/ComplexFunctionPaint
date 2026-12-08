#
# Created by daret on 05.12.2026.
#
import numpy as np
from matplotlib import pyplot as plt


def function(z):
    return np.arcsin(z)

scale = 10

# создаем множества аргументов
x = np.linspace(-scale, scale, 200)
y = np.linspace(-scale, scale, 200)

# создаем наборы аргументов
X, Y = np.meshgrid(x, y, sparse=True)

# множество точек
Z = X + 1j * Y

f = function(Z)

R = np.abs(f) # r-вектор
Phase = np.angle(f) # угол

X, Y = np.broadcast_arrays(X, Y)

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

colors = plt.cm.hsv((Phase + np.pi) / (2 * np.pi))

ax.plot_surface(X, Y, R, facecolors=colors, edgecolor='none')

ax.set_xlabel('Re(z)')
ax.set_ylabel('Im(z)')
ax.set_zlabel('|f(z)|')
plt.show()