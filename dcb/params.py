"""Simulation parameter container interface (placeholder until full code release)."""
from . import RELEASE_NOTICE


class Params:
    """Configuration container for scene-dependent and solver parameters."""

    def __init__(self, **kwargs):
        raise NotImplementedError(RELEASE_NOTICE)
