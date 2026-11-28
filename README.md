# Dynamic Capillary Bonds: A Unified Particle Framework for Multiphase Sand-Water Mixtures

Official repository for the **ACM Transactions on Graphics (TOG) 2026** paper:

> **Dynamic Capillary Bonds: A Unified Particle Framework for Multiphase Sand-Water Mixtures**  
> Yanrui Xu\*, Ruolan Li\*, Yalan Zhang, Alexandru Telea, Jiří Kosinka, Jian Jun Zhang, Jian Chang, Xiaokun Wang†  
> (*\*Equal contribution, †Corresponding author*)

> **Release Status**: This repository currently contains the project overview, repository layout, and CLI framework. The full Taichi GPU solver implementation and bundled benchmark particle assets will be released here upon publication.

---

## Overview

We present **Dynamic Capillary Bonds (DCBs)**, a unified particle-based framework for simulating multiphase sand-water mixtures across dry, moderately wet, and over-saturated regimes. By representing transient capillary cohesion as a saturation-aware dynamic bond topology coupled with porous water transport, free water samples, contact/friction, and local dissipation, the framework captures:

- **Static shape retention** after demolding,
- **Brittle chunking and fracture** under impact or compression,
- **Topology-driven remolding** via bond rehealing after re-contact, and
- **Water infiltration, erosion, and saturation-induced collapse**.

---

## Planned Quick Start (Full Release)

Once the full solver code and particle assets are released, running any benchmark scene will require only pure Python (no C++/CUDA compilation):

```bash
# 1. Install dependencies (Python 3.10-3.12, NVIDIA GPU with CUDA)
pip install -r requirements.txt

# 2. List all included benchmark scenes
python run.py --list

# 3. Run a scene and generate preview frames, preview.mp4, and USD point clouds
python run.py pyramid
```

---

## Benchmark Scenes

Four representative benchmark scenes from the paper will be provided with bundled `.ply` particle assets:

| Scene | Paper Fig. | Command | Description |
|---|---|---|---|
| **Pyramid Demolding** | Fig. 3 | `python run.py pyramid` | Static shape retention of a molded wet-sand pyramid |
| **Bunny-Duck Remolding** | Fig. 6 | `python run.py bunny_duck` | Impact fracture and remolding via bond rehealing |
| **Water-State Tower** | Fig. 11 | `python run.py water_tower --row {dry,wet,over}` | Dry, wet, and over-saturated tower regimes |
| **Dry-Wet Coexistence** | Fig. 12 | `python run.py dry_wet` | Localized jet wetting and dry/wet wedge cutting |

---

## Requirements

- **GPU**: NVIDIA GPU with CUDA support
- **Python**: 3.10–3.12 (tested on Python 3.12)
- **Dependencies**: `taichi`, `numpy`, `plyfile`, `pillow`, `usd-core` (see [`requirements.txt`](requirements.txt))
- **Optional**: `ffmpeg` on `PATH` for automatic MP4 preview assembly

---

## Planned Outputs & Visualization

Each simulation run outputs directly to `out/<scene>`:

- `preview.mp4` — built-in 1280×720 H.264 preview video (auto-assembled when `ffmpeg` is available)
- `jpg/frame_NNNN.jpg` — per-frame shaded point-cloud previews (no external renderer required)
- `usd/frame_NNNN.usdc` & `usd/static.usdc` — binary USD point clouds ready for Blender, Houdini, Omniverse, or `usdview`
- `stats.txt` & `config.json` — per-frame bond/water statistics and run configuration

---

## Repository Structure

```text
.
├── run.py                  # Unified CLI entry point (--list, scene launcher)
├── dcb/
│   ├── __init__.py         # Runtime initialisation interface
│   ├── params.py           # Simulation parameter container interface
│   ├── solver.py           # Unified DCBSolver interface
│   └── io.py               # Asset loading, USD export, and preview rendering interface
├── scenes/
│   ├── common.py           # Shared CLI and driver interface
│   ├── pyramid.py          # Fig. 3: Pyramid Demolding
│   ├── bunny_duck.py       # Fig. 6: Bunny-Duck Remolding
│   ├── water_tower.py      # Fig. 11: Water-State Tower
│   └── dry_wet.py          # Fig. 12: Dry-Wet Coexistence
├── assets/                 # Benchmark particle assets (to be released)
├── requirements.txt
└── LICENSE                 # MIT License
```

---

## Citation

If you find this work useful in your research, please cite:

```bibtex
@article{xu2026dcb,
  author  = {Xu, Yanrui and Li, Ruolan and Zhang, Yalan and Telea, Alexandru and Kosinka, Ji\v{r}\'{i} and Zhang, Jian Jun and Chang, Jian and Wang, Xiaokun},
  title   = {Dynamic Capillary Bonds: A Unified Particle Framework for Multiphase Sand--Water Mixtures},
  journal = {ACM Transactions on Graphics (TOG)},
  year    = {2026},
  note    = {Accepted for publication}
}
```

---

## License

This project is released under the [MIT License](LICENSE).
