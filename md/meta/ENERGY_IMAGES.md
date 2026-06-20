# Brand Covers — Amouranth Only

*Every wiki image is **AMOURANTH brand** — hot rose-gold cowgirl covers. No Ellie panels. No archetype pile-up. No PIL grid.*

---

## Brand masters (`images/cast/brand/`)

| File | Use |
|------|-----|
| `amouranth_home.png` | Home · Issue 28 hero · recruitment · Tide Temple |
| `amouranth_reign.png` | General stack panels · memoriums |
| `amouranth_vulkan.png` | Architecture · shaders · CHIPS · bus · fabric · thermo · observability |
| `amouranth_die.png` | Field Die · Big Grin |
| `amouranth_friends.png` | Issue 30 Friends hero |
| `amouranth_commercial.png` | Commercial licensing ad |

`sync_imagine_covers.py` copies brand masters into `images/wiki/**`, `images/heroes/**`, and `images/ads/`.

---

## Deploy

```bash
python3 scripts/gen_full_wiki.py
```

Edit masters in `images/cast/brand/`, then redeploy. Cast truth: [CAST_PRESENT_DAY.md](CAST_PRESENT_DAY.md) · voice: [APPEAL_EDGE.md](APPEAL_EDGE.md)