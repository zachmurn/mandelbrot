# Mandelbrot Zoom

An animated zoom into the Mandelbrot set, built with [NumPy](https://numpy.org/) and [matplotlib](https://matplotlib.org/). The script picks a point near the boundary of the set and progressively zooms in, bumping the iteration count as the view shrinks so detail keeps emerging.

## Quick start

```bash
# 1. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install numpy matplotlib

# 3. Run the animation
python mandelbrot.py
```

A matplotlib window opens and animates the zoom. To target a different feature, edit `target_x` / `target_y` at the top of `mandelbrot.py` — a few interesting coordinates are listed in the comments. `zoom_factor` controls speed (smaller = faster), and `num_frames` controls length.

## A note on precision

The script uses standard NumPy float64 arithmetic. That gives roughly 15–17 significant decimal digits, which caps useful zoom depth at around 10^14 before pixel coordinates collide and the image turns to mush. Going deeper requires arbitrary-precision arithmetic (e.g. `mpmath`) and a much slower inner loop.
