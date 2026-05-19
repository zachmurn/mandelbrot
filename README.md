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

## In honor of

Built as a small tribute to **Benoît Mandelbrot** — who gave the set this script renders its name and showed the world that roughness has its own geometry — and to **Michael Frame**, whose Fractal Geometry course (MATH 190) at Yale introduced me to all of it.

That class was where I first met iterated function systems, self-similarity across scales, fractional dimensions, and the strange way a simple rule applied over and over can produce coastlines, ferns, and the boundary you see zooming past in this animation. Whatever is good in this code traces back to those lectures.
