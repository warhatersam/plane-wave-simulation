import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

v = 343.0
f = 500.0
omega = 2*np.pi*f
k = omega / v

A = 1.0
phi = 0.0

# Direction: angle theta from +x axis
theta = np.deg2rad(45.0)
kx = k*np.cos(theta)
ky = k*np.sin(theta)

# 2D grid
x = np.linspace(-2, 2.0, 300)
y = np.linspace(-2, 2.0, 300)
X, Y = np.meshgrid(x, y)

fig, ax = plt.subplots()
img = ax.imshow(np.zeros_like(X), origin="lower",
                extent=[x.min(), x.max(), y.min(), y.max()],
                vmin=-A, vmax=A, aspect="auto")
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_title("2D plane wave: p(x,y,t)=A cos(kx x + ky y - ωt + φ)")

dt = 1/9000
t = 0.0
def update(frame):
    global t
    phase = kx*X + ky*Y - omega*t + phi
    p = A*np.cos(phase)
    img.set_data(p)
    t += dt
    return (img,)

ani = FuncAnimation(fig, update, interval=20, blit=True)
plt.show()
