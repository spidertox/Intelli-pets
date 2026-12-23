# Intelli Pets

Official pet pack store for **Intelli AI** (`Settings -> Pets -> Pet Store`).

## Available Pets

| Pet | Id | Style | Author | License |
| --- | --- | --- | --- | --- |
| Capy | `capy` | Calm capybara with hot-spring special | [SantoshKurmi](https://github.com/SantoshKurmi) | CC-BY-4.0 |
| Hoot | `hoot` | Scholarly owl in round glasses | [SantoshKurmi](https://github.com/SantoshKurmi) | CC-BY-4.0 |
| Inky | `inky` | Friendly octopus coding with many arms | [SantoshKurmi](https://github.com/SantoshKurmi) | CC-BY-4.0 |
| Mochi | `mochi` | Cozy cream pixel-art cat | Intelli AI | MIT |
| Nibble | `nibble` | Energetic golden hamster | [SantoshKurmi](https://github.com/SantoshKurmi) | CC-BY-4.0 |
| Nova | `nova` | Glass-blue Intelli pixel-art bot | Intelli AI | MIT |
| Pip | `pip` | Round fluffy penguin chick | [SantoshKurmi](https://github.com/SantoshKurmi) | CC-BY-4.0 |
| Spark | `spark` | Golden starlight spirit | Intelli AI | MIT |
| Sprout | `sprout` | Terracotta potted seedling | [SantoshKurmi](https://github.com/SantoshKurmi) | CC-BY-4.0 |

*Attribution:* `capy`, `hoot`, `inky`, `nibble`, `pip`, and `sprout` are distributed under **CC-BY-4.0**, originally created by [SantoshKurmi](https://github.com/SantoshKurmi), adapted to Intelli's `intelli` manifest metadata block. `mochi`, `nova`, and `spark` are original MIT-licensed packs created for Intelli AI.

## Building the Index

```bash
python3 tools/build.py
```

`tools/build.py` packages each folder under `pets/<id>/` into `dist/<id>.zip` and writes `index.json` (`"format": "intelli-pet-index"`). Pass `--commit <40-char-sha>` to pin downloads to an immutable commit holding the built `dist/` and `previews/` files.
