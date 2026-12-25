"""Model batimetri sintetis: landai pantai di barat, laut dalam di timur, plus seamount."""
import numpy as np


def make_bathymetry(ny=60, nx=100, dx=1000.0, dy=1000.0):
    x = np.arange(nx) * dx
    y = np.arange(ny) * dy
    X, Y = np.meshgrid(x, y)
    depth = 4.0 + 46.0 * (1 - np.exp(-X / (0.35 * nx * dx)))  # kedalaman m (positif)
    seamount = 18.0 * np.exp(-(((X - 0.7 * nx * dx) / (0.16 * nx * dx)) ** 2 + ((Y - 0.55 * ny * dy) / (0.22 * ny * dy)) ** 2))
    depth = np.clip(depth - seamount, 2.0, 60.0)
    return {"H": depth.astype(np.float64), "x": x, "y": y, "dx": dx, "dy": dy}


if __name__ == "__main__":
    b = make_bathymetry()
    print("bathymetry:", b["H"].shape, "| kedalaman min/max (m):", round(float(b["H"].min()), 1), round(float(b["H"].max()), 1))
