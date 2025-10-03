"""
Minimal BSDE solver stub.

Implements the interface::
    y_T = Solver(net, generator).run(x0, key)

The real logic will be filled by later milestones.
"""

from __future__ import annotations
from typing import Callable
import jax, jax.numpy as jnp
import equinox as eqx


class Solver(eqx.Module):
    """Single-step dummy solver — returns zero loss."""

    net: eqx.Module                     # placeholder neural net
    generator: Callable[..., float]     # placeholder driver

    def run(self, x0: jnp.ndarray, key: jax.random.PRNGKey) -> jnp.ndarray:
        """Return scalar dummy loss so tests can assert finiteness."""
        _ = (self.net, self.generator, x0, key)  # keep linters quiet
        return jnp.asarray(0.0, dtype=jnp.float32)