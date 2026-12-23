# Intelli Pets

Official pet pack store for **Intelli AI** (`Settings -> Pets -> Pet Store`).

## Starter Packs

| Pet | Id | Style | License |
| --- | --- | --- | --- |
| Pip | `pip` | Glass-blue Intelli bot (32x32 pixel art) | MIT |
| Mochi | `mochi` | Cozy cream cat (32x32 pixel art) | MIT |
| Spark | `spark` | Golden starlight spirit (32x32 pixel art) | MIT |

## Building the Index

```bash
python3 tools/build.py
```

`tools/build.py` packages each folder under `pets/<id>/` into `dist/<id>.zip` and regenerates `index.json` (`"format": "intelli-pet-index"`). Pass `--commit <40-char-sha>` to pin downloads to an immutable commit holding the built `dist/` and `previews/` files.
