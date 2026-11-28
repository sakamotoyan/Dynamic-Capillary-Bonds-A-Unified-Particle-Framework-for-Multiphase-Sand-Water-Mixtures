#!/usr/bin/env python3
"""Water-State Tower (Fig. 11) — scene script interface (full implementation to be released upon publication)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dcb import RELEASE_NOTICE
from scenes.common import parse_args


def main(argv=None):
    def add_row(ap):
        ap.add_argument("--row", default="over", choices=["dry", "wet", "over"], help="initial water-state regime")

    args = parse_args(default_out=os.path.join("out", "tower_over"), argv=argv, extra_args=add_row)
    raise NotImplementedError(f"[water_tower:{args.row}] {RELEASE_NOTICE}")


if __name__ == "__main__":
    main()
