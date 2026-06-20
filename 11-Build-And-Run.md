# Build & Run — Issues 64–66

**Presenter: Maya** · `Presenter` · Military engineer coveralls — whiteboard + pointing stick. Engine truth underneath.

<p align="center"><img src="images/pages/04-11-build-and-run.png" width="100%" alt="Build and Run" /></p>

> *Tide Temple builds honest binaries, darling.*

## Presenter · Grok

`linux.sh` is the Tide Temple ritual — not optional convenience. It generates the AmouranthOS icon atlas, syncs canvas shaders, compiles SPIR-V, runs CMake with C++23, and copies `vulkan_compute.cache` when present. First cold compile of `x86.comp` can take minutes; cached pipeline drops that to seconds.

## How we operate

```bash
./linux.sh          # full debug build
./linux.sh single   # -j1 + run (shader edit loop)
./linux.sh run      # build + exec
./linux.sh release  # build-release/
./linux.sh dos      # RTX-DOS images → assets/dos/
./linux.sh clean    # purge builds + shader cache
./linux.sh qa       # scripts/qa_ammo_dos.py
```

Binary: `build/bin/Linux/AMOURANTHRTX` · Windows: `./linux.sh windows` · Web: `./linux.sh web`

## The stack

| Step | Script / path |
|------|----------------|
| Icons | `scripts/gen_amouranthos_icons.py` |
| Shader sync | `Navigator/shaders/sync_canvas_shaders.py` |
| SPIR-V | `Navigator/shaders/Makefile` |
| Build | root `CMakeLists.txt`, `g++-14` |
| Cache | `assets/cache/vulkan_compute.cache` |

## Mastery

**Beginner** — `./linux.sh` then `./linux.sh run`. Grep `STATUS` before celebrating green.

**Intermediate** — `single` for shader iteration; `dos` before expecting C: drive content.

**Expert** — `AMOURANTHRTX_SKIP_HOTSWAP=1` in CI; parallel `dos_slice_embed` fixed upstream; validation via `AMOURANTHRTX_VALIDATION=1`.

---

**Next:** [02-Architecture](02-Architecture)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.
