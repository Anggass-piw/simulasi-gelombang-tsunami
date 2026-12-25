"""Animasi propagasi gelombang tsunami dan simpan ke GIF."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import numpy as np
import yaml
from bathymetry import make_bathymetry
from shallow_water_2d import ShallowWater2D

ROOT = Path(__file__).resolve().parents[1]


def run_scenario(cfg):
    b = make_bathymetry(ny=cfg["ny"], nx=cfg["nx"], dx=cfg["dx"], dy=cfg["dy"])
    sim = ShallowWater2D(b["H"], dx=b["dx"], dy=b["dy"], dt=cfg.get("dt"))
    frames = sim.run(cfg["steps"], record_every=cfg["record_every"],
                     x0=int(cfg["nx"] * cfg.get("x0_frac", 0.78)), amplitude=cfg["amplitude"],
                     sigma=cfg["sigma"])
    return b, sim, frames


def animate(cfg, out=ROOT / "outputs/tsunami_wave.gif"):
    out.parent.mkdir(exist_ok=True)
    b, sim, frames = run_scenario(cfg)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    vmax = max(0.2, float(np.abs(frames).max()))
    im = ax.imshow(b["H"], origin="lower", cmap="Blues_r", alpha=0.5, extent=[0, cfg["nx"] * cfg["dx"] / 1000, 0, cfg["ny"] * cfg["dy"] / 1000])
    w = ax.imshow(frames[0], origin="lower", cmap="seismic", vmin=-vmax, vmax=vmax, alpha=0.85,
                  extent=[0, cfg["nx"] * cfg["dx"] / 1000, 0, cfg["ny"] * cfg["dy"] / 1000])
    ax.set_title("Simulasi gelombang tsunami 2D (SWE)")
    ax.set_xlabel("x (km)"); ax.set_ylabel("y (km)")

    def upd(i):
        w.set_data(frames[i])
        ax.set_title(f"Simulasi gelombang tsunami 2D - t = {i * cfg['record_every'] * sim.dt / 60:.1f} menit")
        return w, ax.title

    anim = FuncAnimation(fig, upd, frames=len(frames), blit=False)
    anim.save(out, writer=PillowWriter(fps=cfg.get("fps", 8)))
    plt.close(fig)
    return out


if __name__ == "__main__":
    cfg = yaml.safe_load((ROOT / "configs/scenario_params.yaml").read_text())
    print("animasi:", animate(cfg))
