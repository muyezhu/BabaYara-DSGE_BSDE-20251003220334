import jax, jax.numpy as jnp
from bsde_dsgE.core import Solver
from bsde_dsgE.models import scalar_lucas


def test_solver_runs():
    drift, diff, g, term = scalar_lucas()
    dummy_net = lambda t, x: (jnp.zeros_like(x), jnp.zeros_like(x))
    solver = Solver(dummy_net, g)
    loss = solver.run(jnp.ones((4,)), jax.random.PRNGKey(0))
    assert loss.shape == () and jnp.isfinite(loss)