"""Unified DCB simulator interface (placeholder until full code release)."""
from . import RELEASE_NOTICE


class DCBSolver:
    """Public interface for the Taichi Dynamic Capillary Bonds simulator."""

    def __init__(self, params, sand, bound, bound_group, **kwargs):
        raise NotImplementedError(RELEASE_NOTICE)

    def initial_network(self):
        raise NotImplementedError(RELEASE_NOTICE)

    def step(self):
        raise NotImplementedError(RELEASE_NOTICE)

    def positions(self):
        raise NotImplementedError(RELEASE_NOTICE)

    def bond_stats(self):
        raise NotImplementedError(RELEASE_NOTICE)
