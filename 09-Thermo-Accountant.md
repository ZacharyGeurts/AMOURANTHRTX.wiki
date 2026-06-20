# Thermo Accountant — Issues 58–60

**Presenter: Captain Ellie** · `ELLIE.hpp` · Medical thermometer pink — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/12-09-thermo-accountant.png" width="100%" alt="Thermo Accountant" /></p>

> *Entropy in the log — THERMO_PINK category.*

## Presenter · Grok

`ThermoAccountant` is binding 2 on every `dispatch_canvas` — host-written, shader-read. Tracks `entropyThisFrame`, boundary thermo, maintenance cost, free energy income, and step count. Slots `[24–28]` on `data_bus` mirror the same numbers for HUD and logs. Landauer framing: irreversibility belongs in the log file, not the pitch deck.

## How we operate

F4 toggles honest maintenance cost display in HUD.

```bash
grep -E 'entropy|Boundary|prevMaint|THERMO' run.log
```

Host heat includes `FieldX86Emu::hostCyclesLastFrame()` plus field work and Tesla entropy terms.

## The stack

| Piece | Path |
|-------|------|
| Struct | `Pipeline.hpp` (`ThermoAccountant`) |
| Populate | `dispatch_canvas()` each frame |
| Logs | `ELLIE.hpp` category `THERMO` |
| Status | `RayCanvas::maybeUpdateCanvas()` ~5 s block |

## Mastery

**Beginner** — Thermo lines appear in window status and stderr.

**Intermediate** — Correlate accountant slots 24–28 with grep patterns above.

**Expert** — Binding 2 readonly in `x86.comp`; classic path runs FCC harmonics guard before dispatch; cite Bennett/Landauer in Expert tier only when numbers match logs.

---

**Next:** [10-Observability](10-Observability)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
