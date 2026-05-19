import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def mandelbrot(xmin, xmax, ymin, ymax, width=600, height=600, max_iter=200):
    x = np.linspace(xmin, xmax, width)
    y = np.linspace(ymin, ymax, height)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y
    Z = np.zeros_like(C)
    div_time = np.zeros(C.shape, dtype=int)
    for i in range(max_iter):
        mask = np.abs(Z) <= 2
        Z[mask] = Z[mask]**2 + C[mask]
        div_time[mask] = i
    return div_time

# Target point to zoom into (pick one from the famous targets list)
target_x = -0.7453
target_y = 0.1127
# Or try: (-0.16, 1.0405), (-1.25066, 0.02012), (-0.7269, 0.1889)

# Animation parameters
initial_span = 3.0
zoom_factor = 0.95   # smaller = faster zoom (0.9 fast, 0.98 slow)
num_frames = 200

fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xticks([])
ax.set_yticks([])

# Initial frame
span = initial_span
img_data = mandelbrot(target_x - span/2, target_x + span/2,
                       target_y - span/2, target_y + span/2)
im = ax.imshow(img_data, cmap='twilight_shifted',
               extent=[target_x - span/2, target_x + span/2,
                       target_y - span/2, target_y + span/2])

def update(frame):
    global span
    span *= zoom_factor
    # Bump iterations as we zoom deeper
    iters = int(200 + 30 * np.log10(initial_span / span + 1))
    new_data = mandelbrot(target_x - span/2, target_x + span/2,
                           target_y - span/2, target_y + span/2,
                           max_iter=iters)
    im.set_data(new_data)
    im.set_extent([target_x - span/2, target_x + span/2,
                   target_y - span/2, target_y + span/2])
    ax.set_title(f"Zoom: {initial_span/span:.1f}x  |  iter: {iters}")
    return [im]

ani = FuncAnimation(fig, update, frames=num_frames, interval=50, blit=False, repeat=False)
plt.show()