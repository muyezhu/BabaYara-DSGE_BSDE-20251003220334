"""Minimal solver primitives for the DSGE BSDE project.

This module provides a :class:`Solver` class with a deliberately small
API so that the very first unit tests can import and instantiate it
without relying on any heavy numerical dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class Solver:
    """Dummy solver that simply stores a reference to the model.

    Parameters
    ----------
    model:
        An arbitrary object describing the BSDE model.  The concrete
        interface will be defined in later milestones; for now the solver
        merely keeps the reference so the smoke tests can assert that an
        instance can be created.
    """

    model: Any

    def run(self, *args: Any, **kwargs: Any) -> None:
        """Placeholder execution hook.

        The real solver implementation will return solution statistics
        once the rest of the project is filled in.  For the initial seed
        we expose the method so that future tests have an entry point to
        expand upon, but we deliberately leave it as a no-op.
        """

        return None
