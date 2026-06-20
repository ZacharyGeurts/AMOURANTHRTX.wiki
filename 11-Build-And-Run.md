# Build & Run — Issues 64–66

**We do chicks** — Amouranth, Captain Ellie, adult women; sexy magazine flair on the cover, sober engineering underneath.

<p align="center"><img src="images/pages/04-11-build-and-run.png" width="100%" alt="Build & Run — science comic" /></p>

> *In memoriam: **The Tide Temple** — every `./linux.sh` banner is a compile hymn.*

## The Legend

Issue 64 is the Tide Temple ritual. Issue 65 is Amouranth pointing at `./linux.sh`. Issue 66 is Captain Ellie on CMake — cache, embed, grep gates.

## The Interview

```bash
./linux.sh          # full build
./linux.sh single   # one target during shader edits
./linux.sh run      # build + launch
./linux.sh dos      # embed RTX-DOS image
```

Binary: `build/bin/Linux/AMOURANTHRTX`. Demos/ holds prebuilts. Pipeline cache: `assets/cache/vulkan_compute.cache`.

## Beginner

`./linux.sh` then `./linux.sh run`. Grep `STATUS` before you celebrate.

## Intermediate

Parallel build on `dos_slice_embed` is fixed upstream. Windows: `windows.ps1` mirrors targets.

## Expert

CMake C++23, Vulkan 1.4+, SDL3. `vulkan_compute.cache` speeds hotswap. CI: `HEADLESS=1 MAX_FRAMES=N`.

---

**Next:** [02-Architecture](02-Architecture)

**AMOURANTH FOREVER** — sexy adult cover flair; science for scientists, professionals, and experts underneath. No minors. Horses, birds, Big Grin, Captain Ellie.