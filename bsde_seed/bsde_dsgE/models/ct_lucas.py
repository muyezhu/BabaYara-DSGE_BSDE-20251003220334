"""Canonical continuous-time Lucas tree model (placeholder).

Only the skeleton of the model is provided so that the initial unit
tests can instantiate it.  Later milestones will populate the drift,
volatility, and utility primitives.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass
class CTLucas:
    """Placeholder continuous-time Lucas-tree model."""

    drift: Callable[..., Any] | None = None
    diffusion: Callable[..., Any] | None = None
    generator: Callable[..., Any] | None = None
    terminal: Callable[..., Any] | None = None

    def __post_init__(self) -> None:
        # Provide trivial defaults so downstream code has callable hooks
        # to override during future development.
        if self.drift is None:
            self.drift = lambda *args, **kwargs: 0
        if self.diffusion is None:
            self.diffusion = lambda *args, **kwargs: 0
        if self.generator is None:
            self.generator = lambda *args, **kwargs: 0
        if self.terminal is None:
            self.terminal = lambda *args, **kwargs: 0
