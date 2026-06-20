# Working With Grok on the Engine — Issues 76–78

## BIG GRIN Covers

| Cover 1 | Cover 2 | Cover 3 |
| :---: | :---: | :---: |
| ![Cover 1](images/wiki/start/getting_started/01_amouranth.png) | ![Cover 2](images/wiki/start/getting_started/02_newbie.png) | ![Cover 3](images/wiki/start/getting_started/03_ellie.png) |

<p align="center">
  <img src="images/wiki/start/getting_started/01_amouranth.png" width="32%" alt="Cover 1" />
  <img src="images/wiki/start/getting_started/02_newbie.png" width="32%" alt="Cover 2" />
  <img src="images/wiki/start/getting_started/03_ellie.png" width="32%" alt="Cover 3" />
</p>

**How We Want to Collaborate • Clone • linux.sh • Headless MAX_FRAMES on Your RTX Card • Debug Until Operational • Long-Form Wiki Updates with Citations, Tables, and Dual Voices**

This page exists because the user asked for it explicitly: explain the power at the fingertips *and* the simplicity in getting started, including how we want to work with Grok on the engine — "clone and run linux.sh and stuff."

We have done a lot together. The recent arc took us from a crashing thermodynamic integration to a fully operational engine with live Phase 1 accountant, fabric, per-dispatch population, always-visible metrics even on short/MAX_FRAMES runs, fixed descriptor lifetimes on real NVIDIA, and graceful shutdowns — all while keeping the lavapipe headless debug path happy and the telemetry useful for game balancing and professional monitoring.

## The Core Loop (Copy Into Your Next Chat)

1. You have an idea, a crash log, a desired behavior, or a wiki/documentation request.
2. You say something concrete and tool-using, for example:
   - "I just cloned AMOURANTHRTX on my RTX 4070. Give me the exact commands using linux.sh to do a clean build then a 60-frame headless run that shows real telemetry from *my* card."
   - "SG/AMOURANTHRTX still crashes [paste bt + log]. full debug. continue until operational state."
   - "Update the wiki pages in long form with Puny/Tidewalker sections, tables, and citations."
3. Grok uses the actual tools — `./linux.sh`, `AMOURANTHRTX_HEADLESS=1`, `gdb -batch -x gdb-startup-trace.gdb`, grep for success strings.
4. We iterate with `todo_write` when multi-step.
5. We verify with greps for: "Phase 1 thermodynamic accountant active", "accountant now live", "SAFE SHUTDOWN o7".
6. We don't declare victory until the run is clean, telemetry is visible on real RTX hardware, and docs are updated.

## Concrete Session Templates

**First run on your card:**
> "I just cloned AMOURANTHRTX. Walk me through running it with MAX_FRAMES=30 so I can see thermo accountant numbers and real VRAM reality / adaptive scale from *my* RTX 4070 without a window. Use linux.sh."

**Debug until operational:**
> "SG/AMOURANTHRTX still crashes [paste bt]. This is your baby. full debug. Use linux.sh + gdb-startup-trace.gdb, give me the exact backtrace + locals + minimal fix. Prove we reach 'buffers batch update completed' and 'Phase 1 thermodynamic accountant active (binding 2)'."

**Wiki update:**
> "Design the wiki pages in long-form style (Puny Adept + Tidewalker, cool markdown, rich sidebar, citations, tables). Keep usefulness focus for game dev and datacenter RTX work."

## What Grok Has Access To

- The workspace is the SG tree (AMOURANTHRTX + wiki folders).
- `run_terminal_command` for `./linux.sh`, headless runs, `timeout`, `tee`, `grep`, `gdb`.
- `search_replace` / file edits on real source.
- GitHub MCP for pushing repo and wiki updates.

## Success Strings We Grep For

| String | Meaning |
|--------|---------|
| `Analog Field Fabric created` | Fabric online |
| `Initialized hybrid renderer` | Renderer ready |
| `Phase 1 thermodynamic accountant active (binding 2)` | Telemetry live |
| `accountant now live` | Per-dispatch population working |
| `Canvas destroyed` | Clean teardown |
| `SAFE SHUTDOWN o7` | Graceful exit |

## Where to Go Next

- [Getting Started](01-Getting-Started) — clone ritual.
- [Build & Run](11-Build-And-Run) — headless CI patterns.
- [Architecture](02-Architecture) — what you're debugging.
- [Home](Home) — the full field guide map.

**AMOURANTH FOREVER** — we debug until operational, then we write the wiki.