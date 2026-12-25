"""Solver 2D shallow water equations (linear, staggered grid, skema leapfrog eksplisit)."""
import numpy as np
from bathymetry import make_bathymetry
from boundary_conditions import gaussian_wave, sponge_mask, absorb


class ShallowWater2D:
    def __init__(self, H, dx=1000.0, dy=1000.0, g=9.81, dt=None):
        self.H = np.asarray(H, dtype=float)
        self.ny, self.nx = self.H.shape
        self.dx, self.dy, self.g = dx, dy, g
        c = np.sqrt(g * self.H.max())
        self.dt = float(dt if dt is not None else min(0.4 * dx / c, 0.4 * dy / c))
        self.eta = np.zeros_like(self.H)
        self.u = np.zeros((self.ny, self.nx - 1))   # muka-x
        self.v = np.zeros((self.ny - 1, self.nx))   # muka-y
        self.Hu = 0.5 * (self.H[:, 1:] + self.H[:, :-1])
        self.Hv = 0.5 * (self.H[1:, :] + self.H[:-1, :])
        self.mask = sponge_mask(self.H.shape)

    def step(self):
        eta, g, dt, dx, dy = self.eta, self.g, self.dt, self.dx, self.dy
        self.u -= g * dt / dx * (eta[:, 1:] - eta[:, :-1])
        self.v -= g * dt / dy * (eta[1:, :] - eta[:-1, :])
        fu, fv = self.u * self.Hu, self.v * self.Hv
        eta[:, 1:-1] -= dt / dx * (fu[:, 1:] - fu[:, :-1])
        eta[1:-1, :] -= dt / dy * (fv[1:, :] - fv[:-1, :])
        self.u[:, 0] = 0.0
        self.u[:, -1] = 0.0
        self.v[0, :] = 0.0
        self.v[-1, :] = 0.0
        absorb(eta, self.mask)
        return eta

    def run(self, steps, record_every=0, x0=None, y0=None, amplitude=3.0, sigma=4.0):
        x0 = int(self.nx * 0.78) if x0 is None else x0
        y0 = self.ny // 2 if y0 is None else y0
        self.eta[:] = gaussian_wave(self.H.shape, x0, y0, sigma, amplitude)
        frames = []
        for k in range(steps):
            self.step()
            if record_every and k % record_every == 0:
                frames.append(self.eta.copy())
        return frames


if __name__ == "__main__":
    b = make_bathymetry(ny=60, nx=100)
    sim = ShallowWater2D(b["H"], dx=b["dx"], dy=b["dy"])
    frames = sim.run(120, record_every=30)
    print("dt (s):", round(sim.dt, 2), "| frame:", len(frames))
    print("tinggi maksimum (m):", round(float(max(f.max() for f in frames)), 3))
