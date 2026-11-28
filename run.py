#!/usr/bin/env python3
"""Unified CLI launcher for Dynamic Capillary Bonds (DCB) benchmark scenes.

Examples:
    python run.py --list
    python run.py pyramid
    python run.py bunny_duck
    python run.py water_tower --row over
    python run.py dry_wet
"""
import argparse
import importlib
import sys

SCENES = {
    "pyramid":     ("scenes.pyramid",     "Fig. 3",  "Pyramid Demolding (static shape retention)"),
    "bunny_duck":  ("scenes.bunny_duck",  "Fig. 6",  "Bunny-Duck Remolding (brittle fracture & rehealing)"),
    "water_tower": ("scenes.water_tower", "Fig. 11", "Water-State Tower (--row dry | wet | over)"),
    "dry_wet":     ("scenes.dry_wet",     "Fig. 12", "Dry-Wet Coexistence (localized wetting & wedge cut)"),
}


def print_scenes():
    print("Dynamic Capillary Bonds (ACM TOG 2026) — Benchmark Scenes:\n")
    print(f"  {'scene':13s} {'paper':8s} description")
    print(f"  {'-' * 13} {'-' * 8} {'-' * 52}")
    for name, (_, fig, desc) in SCENES.items():
        print(f"  {name:13s} {fig:8s} {desc}")
    print("\nNote: Full Taichi solver code and benchmark particle assets will be released upon publication.")


def main():
    ap = argparse.ArgumentParser(
        description="CLI framework for Dynamic Capillary Bonds (DCB) benchmark scenes.",
        add_help=False,
    )
    ap.add_argument("scene", nargs="?", choices=list(SCENES), help="scene name")
    ap.add_argument("--list", action="store_true", help="list benchmark scenes and exit")
    ap.add_argument("-h", "--help", action="store_true", help="show help message")
    known, rest = ap.parse_known_args()

    if known.list:
        print_scenes()
        return

    if known.scene is None:
        ap.print_help()
        print()
        print_scenes()
        sys.exit(0 if known.help else 2)

    mod = importlib.import_module(SCENES[known.scene][0])
    if known.help:
        rest = ["--help"] + rest
    mod.main(rest)


if __name__ == "__main__":
    main()
