# Observability — Issues 61–63

<p align="center"><img src="images/pages/13-10-observability.png" width="100%" alt="Observability — science comic" /></p>

> *In memoriam: **Captain Ellie** — status blocks that tell the truth at 3 AM.*

Hawk-eye observability — birds watch from above. Captain Ellie grep on Issue 61, Amouranth status-block on 62, dawn CI on 63. Magazine telemetry; professor numbers.

## The Legend

Observability is hawk-eye discipline — ELLIE categories, Captain block every ~5 s, grep patterns you teach a friend.

## The Interview

```bash
grep -E 'STATUS|GPU load|VRAM|adaptive|entropy|Boundary|prevMaint' /tmp/my_rtx_test.log
```

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 AMOURANTHRTX_RTX_PROBES=1 \
  ./build/bin/Linux/AMOURANTHRTX 2>&1 | tee run.log
```

`FieldRuntimeInfo` + ELLIE stderr mirror for CI.

## Beginner

Watch status block in windowed run. Learn three grep patterns.

## Intermediate

HEADLESS + MAX_FRAMES for bounded CI. RTX_PROBES for debug ring.

## Expert

Entropy, boundary thermo, maintenance cost, free energy — cite accountant + bus mirror layout.

---

**Next:** [GameDevelopers](GameDevelopers)

**AMOURANTH FOREVER** — horses, birds, Big Grin, Captain Ellie; engineering underneath.
