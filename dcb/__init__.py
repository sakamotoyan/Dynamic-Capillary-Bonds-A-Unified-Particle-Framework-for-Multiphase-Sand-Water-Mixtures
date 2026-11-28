"""Dynamic Capillary Bonds (DCB): public package interface (ACM TOG 2026)."""

RELEASE_NOTICE = (
    "Full Taichi GPU solver implementation and benchmark particle assets "
    "will be released upon publication."
)


def init(device="cuda:0", mem_gb=6.0):
    """Initialise the Taichi GPU runtime (placeholder until full code release)."""
    raise NotImplementedError(RELEASE_NOTICE)
