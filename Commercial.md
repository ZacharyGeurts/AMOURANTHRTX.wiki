# Commercial Licensing — Issues 73–75

**Presenter:** Amouranth · repository `LICENSE` · Military dress uniform persona for dual-licensed deployment terms.

---

## Overview

AMOURANTHRTX ships under a dual-license model declared in the repository root `LICENSE`. Non-commercial use falls under **GNU General Public License v3.0 (or later)**. Commercial deployment—shipping a product that derives revenue from engine integration—requires a separate commercial agreement with the rights holder. The engine binaries and feature set are identical across tiers; licensing changes the **legal wrapper**, not the compile-time `#ifdef` surface.

The Issue 73–75 cover frames military dress-uniform formality for licensing clarity. Do not infer contractual terms from cover art, presenter cards, or wiki prose. Read `LICENSE` in the cloned repository and contact `gzac5314@gmail.com` for commercial paperwork before revenue-bearing deployment.

## License tiers

| Tier | Terms | Operator path |
|------|-------|---------------|
| Free / OSS | GPL v3+ non-commercial | Clone, build, research, personal use |
| Commercial | 3% profit share (contact rights holder) | Revenue-bearing products require agreement |

Repository `LICENSE` states:

```
Dual Licensed:
1. GNU General Public License v3.0 (or later) (GPL v3)
2. Commercial licensing: 3% profit share gzac5314@gmail.com
```

Header files throughout `Navigator/engine/` carry matching dual-license notices (`// Dual licensed: GPL v3 or commercial`). The same notice appears on `Pipeline.hpp`, `RayCanvas.hpp`, `ELLIE.hpp`, and related spine files.

## What is not tier-gated

Features are **not** tier-gated in code. The following subsystems are available under GPL non-commercial use without a commercial key or license server:

| Subsystem | Availability |
|-----------|--------------|
| Field Die (`x86.comp`) | Full |
| RTX-DOS guest + AmouranthOS | Full |
| CHIPS emulators (NES, Genesis, SMS, SNES, A2600) | Full |
| Classic thermo+RT canvases | Full |
| Hardware ray tracing paths | Full (GPU permitting) |
| RTX-DOS guest tooling inside the die | Full |

Commercial licensing addresses **legal permission to ship for revenue**, not unlock flags in the binary. A commercial integrator receives the same `./linux.sh run` artifact as a research operator.

## GPL obligations (all tiers)

Even under non-commercial GPL use, standard copyleft obligations apply:

| Obligation | Practice |
|------------|----------|
| Source offer | Provide corresponding source when distributing binaries |
| License notice | Retain `LICENSE` and per-file copyright headers |
| Derivative works | GPL applies to modified engine code distributed to third parties |
| Combined works | Understand how your application links or embeds engine components |

RTX-DOS guest tooling, CHIPS emulator silicon, and shader sources inside the die path remain subject to GPL obligations when you distribute modified engine builds. Third-party assets (fonts under OFL, MS-DOS reference under MIT) carry their own licenses documented in subtree `LICENSE` files.

## Commercial inquiry workflow

1. **Clone and evaluate** under GPL non-commercial terms:

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX && ./linux.sh run
```

2. **Read** repository `LICENSE` and identify integration surface (embedded die, forked host, shader-only reuse).
3. **Contact** `gzac5314@gmail.com` with deployment scope, revenue model, and distribution channels.
4. **Execute** commercial agreement before revenue-bearing release.
5. **Maintain** GPL notice compliance for any OSS components you redistribute alongside commercial builds.

## Relationship to wiki and presenters

Presenter cover art is stylized homage—not legal counsel. Wiki pages document engine behavior from headers; they do not amend `LICENSE`. When Grok or cover bubbles disagree with `LICENSE`, the repository file wins.

## Mastery tiers

**Beginner** — Clone and run under GPL for personal research and evaluation. Retain `LICENSE` in any fork you publish.

**Intermediate** — Before shipping a product, distinguish research use (GPL) from revenue deployment (commercial contact required). Audit combined-work implications if your game executable bundles engine sources or modified shaders.

**Expert** — GPL obligations (source offer, notices) apply even when using RTX-DOS guest tooling inside the Field Die. Commercial integrators should document which engine subsystems ship in the product and maintain correspondence with rights holder for the 3% profit-share terms.

---

<p align="center"><img src="images/pages/17-commercial.png" width="100%" alt="Presenter card — Commercial Licensing" /></p>

**Next:** [WorkingWithGrok](WorkingWithGrok)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.