"""
Minimal *scalar* Lucas-tree model.

Provides drift, diffusion, generator, terminal — but they only return
zeros for now.  Enough for the first unit-test and to give Codex a
template to expand.
"""

from __future__ import annotations
import jax.numpy as jnp


def scalar_lucas():
    drift = lambda x: jnp.zeros_like(x)
    diff  = lambda x: jnp.zeros_like(x)
    generator = lambda x, y, z: jnp.zeros_like(x)
    terminal  = lambda x: jnp.zeros_like(x)
    return drift, diff, generator, terminal