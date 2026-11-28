"""Shared CLI and scene driver interface."""
import argparse
import os
from dcb import RELEASE_NOTICE

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_ASSETS = os.path.join(REPO_ROOT, "assets")


def parse_args(default_out=None, argv=None, extra_args=None):
    ap = argparse.ArgumentParser()
    if extra_args is not None:
        extra_args(ap)
    ap.add_argument("--assets", default=DEFAULT_ASSETS, help="directory containing the .ply particle assets")
    ap.add_argument("--out", default=default_out, help="output directory")
    ap.add_argument("--sim_time", type=float, default=None, help="simulated duration [s]")
    ap.add_argument("--fps", type=int, default=30, help="output frames per second")
    ap.add_argument("--no_usd", action="store_true", help="skip binary .usdc export")
    ap.add_argument("--no_jpeg", action="store_true", help="skip built-in 1280x720 JPEG previews")
    ap.add_argument("--no_video", action="store_true", help="skip automatic preview.mp4 encoding")
    ap.add_argument("--device", default="cuda:0", help="CUDA device, e.g. cuda:0")
    ap.add_argument("--mem_gb", type=float, default=6.0, help="Taichi GPU memory pool [GB] (<=0 for auto)")
    return ap.parse_args(argv)


def run(*args, **kwargs):
    raise NotImplementedError(RELEASE_NOTICE)
