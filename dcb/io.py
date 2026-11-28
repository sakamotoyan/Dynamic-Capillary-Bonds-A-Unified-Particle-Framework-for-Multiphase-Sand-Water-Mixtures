"""I/O and visualization interface: PLY assets, binary USD export, JPEG previews, and MP4 encoding."""
from . import RELEASE_NOTICE


def load_asset(asset_dir, name, spacing, offset=(0.0, 0.0, 0.0)):
    raise NotImplementedError(RELEASE_NOTICE)


def write_usdc(path, groups, radius):
    raise NotImplementedError(RELEASE_NOTICE)


class Preview:
    """Background 1280x720 point-cloud preview renderer interface."""

    def __init__(self, view_lo, view_hi, size=(1280, 720), workers=3):
        raise NotImplementedError(RELEASE_NOTICE)

    def submit(self, path, groups, radius):
        raise NotImplementedError(RELEASE_NOTICE)

    def close(self):
        raise NotImplementedError(RELEASE_NOTICE)


def encode_video(jpg_dir, out_mp4, fps=30):
    raise NotImplementedError(RELEASE_NOTICE)
