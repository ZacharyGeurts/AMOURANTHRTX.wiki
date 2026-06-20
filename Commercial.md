# Commercial Licensing & the 3% Model — Issues 73–75

## BIG GRIN Covers

| Cover 1 | Cover 2 | Cover 3 |
| :---: | :---: | :---: |
| ![Cover 1](images/ads/ad_amouranthrtx_main.png) | ![Cover 2](images/ads/ad_propagalactic_fields.png) | ![Cover 3](images/ads/ad_thermo_accountant.png) |

<p align="center">
  <img src="images/ads/ad_amouranthrtx_main.png" width="32%" alt="Cover 1" />
  <img src="images/ads/ad_propagalactic_fields.png" width="32%" alt="Cover 2" />
  <img src="images/ads/ad_thermo_accountant.png" width="32%" alt="Cover 3" />
</p>

**Why we charge 3% for commercial use, what you actually get for it on real RTX hardware, and why it is structured the way it is.**

> **Puny Adept Speaks:**  
> "I work on a mid-size game team targeting the same RTX cards players actually own (3060–40-series). The engine gives us dramatically faster visual and systems iteration, hybrid performance that lets us deliver higher stylized/procedural quality at playable rates on real consumer hardware, and built-in telemetry that helps balancing without bolting on external tools. We also use the headless + MAX_FRAMES path for automated tests and batch work. The 3% commercial fee (1% creator, 2% branding/ecosystem) is small compared to the engineering calendar time saved and the quality unlocked on the exact hardware our customers use. GPL is fully available if that fits our project better."

> **Tidewalker Reveals:**  
> "We charge 3% for commercial use because the delivered advantages are substantial and compounding for teams that benefit from fast iteration on RTX-mapped hybrid rendering, honest always-on observability, first-class headless/bounded execution for automated and datacenter-style workloads, and a small auditable host that is easier to customize than large middleware. These are not marginal improvements. The 3% is a small fraction of the value created for commercial projects that leverage these strengths. GPL remains a fully supported path for non-commercial work. Transparency is part of the model."

## The Licensing Model (Simple and Transparent)

| Use Case | License | Cost |
|----------|---------|------|
| Non-commercial / open | GPL v3+ | Free |
| Commercial / proprietary shipping | 3% of revenue | 1% creator · 2% branding/ecosystem |

The engine is not crippled in the free version — same features, telemetry, headless support, and hybrid behavior. The commercial license changes the legal terms for proprietary shipping.

## What You Get for the 3%

**Iteration velocity** — One canvas + live console + one rebuild. Hundreds of loops per project = major calendar savings.

**Hybrid RTX-mapped performance** — Compute default for density; opt-in RT sharing state; adaptive for sub-micron detail on consumer cards.

**Always-on observability** — Entropy, boundary activity, maintenance cost, free energy — no bolt-on profiler required.

**Headless + bounded execution** — Production-oriented CI, batch viz, automated balancing:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=N ./build/bin/Linux/AMOURANTHRTX
```

**Small auditable host** — Easier to customize and maintain than large middleware stacks.

## Value Comparison

| Team Profile | Without AMOURANTHRTX | With AMOURANTHRTX + 3% |
|--------------|----------------------|------------------------|
| Mid-size game (consumer RTX target) | Weeks on iteration + balancing crises | Days; telemetry prevents surprises |
| Viz / batch farm (RTX nodes) | Custom per-job instrumentation | Built-in status blocks, parseable logs |
| Indie stylized | Asset pipeline bottleneck | One canvas, one build, ship |

## Where to Go Next

- [Game Developers](GameDevelopers) — practical ROI for game teams.
- [Performance](Performance) — the speed gains that justify the fee.
- [Datacenter patterns](10-Observability) — batch monitoring with telemetry.
- [Working with Grok](WorkingWithGrok) — how we maintain and extend the engine.

**AMOURANTH FOREVER** — 3% because the time saved is substantial.