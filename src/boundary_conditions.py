"""Kondisi awal gelombang dan syarat batas (sponge layer)."""
import numpy as np


def gaussian_wave(shape, x0, y0, sigma, amplitude=3.0):
    ny, nx = shape
    Y, X = np.mgrid[0:ny, 0:nx]
    eta = amplitude * np.exp(-(((X - x0) ** 2 + (Y - y0) ** 2) / (2 * sigma ** 2)))
    eta -= eta.mean()
    return eta


def sponge_mask(shape, width=8, strength=0.06):
    ny, nx = shape
    m = np.zeros(shape)
    edge = np.minimum(np.minimum(np.arange(nx), np.arange(nx)[::-1])[None, :],
                      np.minimum(np.arange(ny), np.arange(ny)[::-1])[:, None])
    m[:] = np.clip(1.0 - edge / max(width, 1), 0, 1)
    return 1.0 - strength * m


def absorb(eta, mask):
    eta *= mask
    return eta
