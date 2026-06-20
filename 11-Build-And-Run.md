# Build & Run — Issues 64–66

**Presenter:** Maya · build engineer persona · `linux.sh` as the single source of truth for compile, cache, and launch.

---

## Overview

AMOURANTHRTX builds through one bash entry point: `./linux.sh` at the repository root. The script coordinates asset generation, shader compilation, CMake configuration, binary output placement, optional RTX-DOS image staging, and launch modes (native, Wine, Web server, gdb). Treat any manual `cmake` invocation as a debug path only—the Tide Temple script encodes the supported compiler flags, generator choice, and cache copy locations that operators and CI should rely on.

The default artifact is a **debug Linux** binary at `build/bin/Linux/AMOURANTHRTX`. Release, Windows cross-compile, and Emscripten Web builds use parallel build directories with the same shader and icon prerequisites.

## Build pipeline (what `linux.sh` actually runs)

Each `./linux.sh` invocation performs the following in order:

| Step | Command / path | Output |
|------|----------------|--------|
| 1. Icon atlas | `python3 scripts/gen_amouranthos_icons.py` | AmouranthOS texture assets for desktop chrome |
| 2. Browser detect | `scripts/detect_browsers.py` (Linux only) | Optional launcher hints |
| 3. Shader sync | `python3 Navigator/shaders/compute/sync_canvas_shaders.py` | Canonical `.comp` sources for CANVAS + field themes |
| 4. SPIR-V compile | `make -C Navigator/shaders BUILD_TYPE=Debug\|Release -jN` | `assets/shaders/*.spv` via glslc |
| 5. CMake configure | `build/`, `build-release/`, `build-windows/`, or `build-web/` | Generator: Unix Makefiles or Ninja (`--ninja`) |
| 6. Compile | `cmake --build . -jN` | Platform binary under `bin/Linux`, `bin/Windows`, or `bin/Web` |
| 7. Pipeline cache | Copy `cache/vulkan_compute.cache` → `build/bin/Linux/cache/` when present | Warm VkPipelineCache for `x86.comp` (~seconds vs cold multi-minute compile) |

Linux debug configure explicitly sets **GCC 14**:

```bash
cmake .. -DCMAKE_CXX_COMPILER=g++-14 -DCMAKE_C_COMPILER=gcc-14 \
         -DCMAKE_BUILD_TYPE=Debug -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
```

Windows cross-compile requires `x86_64-w64-mingw32-g++` and `Toolchain-mingw64.cmake`. Web builds set `-DBUILD_FOR_WEB=ON` and expect Emscripten in the environment.

## Operator commands

```bash
./linux.sh              # full debug build (default)
./linux.sh run          # build + launch Linux debug binary
./linux.sh single       # -j1 build + run (shader edit loop)
./linux.sh release      # build-release/bin/Linux/AMOURANTHRTX
./linux.sh windows      # cross-compile → build-windows/bin/Windows/AMOURANTHRTX.exe
./linux.sh web          # Emscripten → build-web/bin/Web/AMOURANTHRTX.html
./linux.sh web run      # build web + python http.server on :8000
./linux.sh gdb          # launch under gdb with `run` preset
./linux.sh ninja        # use Ninja generator
./linux.sh clean        # purge all build dirs + shader make clean
./linux.sh dos          # install RTX-DOS images → assets/dos/
./linux.sh dos --force  # re-download and rebuild guest images
./linux.sh qa           # scripts/qa_ammo_dos.py full DOS/Windows QA
./linux.sh bench        # scripts/bench_dos_suite.py (optional --dosbox, --quick)
./linux.sh win31        # Windows 3.1 MCSE+I setup checklist
./linux.sh -h           # full banner help
```

**Binary paths**

| Target | Path |
|--------|------|
| Linux debug | `build/bin/Linux/AMOURANTHRTX` |
| Linux release | `build-release/bin/Linux/AMOURANTHRTX` |
| Windows | `build-windows/bin/Windows/AMOURANTHRTX.exe` |
| Web | `build-web/bin/Web/AMOURANTHRTX.html` |

On `./linux.sh run`, if `assets/dos/rtx_dos720.img` or `rtx_dos_hd.img` is missing, the script automatically invokes `./linux.sh dos` before exec—guest `C:\>` content depends on those images.

Linux desktop integration: when `assets/AMOURANTHRTX.desktop` exists, `run` writes `~/.local/share/applications/amouranthrtx.desktop` with substituted binary and root paths.

## Shader and cache discipline

Field Die startup latency is dominated by **first** `x86.comp` Vulkan pipeline creation. The repository ships (or generates) `cache/vulkan_compute.cache`; `linux.sh` copies it beside the binary so `Pipeline::ensure_pipeline_cache()` hits a warm cache on operator machines.

For iterative shader work:

- Edit sources under `Navigator/shaders/compute/`.
- Run `make -C Navigator/shaders` or full `./linux.sh single` to avoid oversubscribing `-j$(nproc)` during tight loops.
- Use `AMOURANTHRTX_SKIP_HOTSWAP=1` in CI so dispatch uses **prebuilt** SPIR-V only—no background compile thread.

Validation layers are **off** unless `AMOURANTHRTX_VALIDATION=1` is set at launch (`navigator_main` unsets loader layer env vars otherwise).

## Headless and CI runs

After build, bounded verification without a display:

```bash
AMOURANTHRTX_HEADLESS=1 AMOURANTHRTX_MAX_FRAMES=120 ./build/bin/Linux/AMOURANTHRTX
```

Expect `CANVAS`, `THERMO`, and `STATUS` categories in stderr; exit code 0 after frame budget exhaustion. Pair with `./linux.sh qa` for guest-level regression once DOS images are installed.

## Mastery tiers

**Beginner** — `./linux.sh` then `./linux.sh run`. Confirm binary path and at least one `STATUS` log line before assuming success. Run `./linux.sh dos` if guest shell commands report missing drive images.

**Intermediate** — Use `single` for shader iteration; `release` for perf baselines; `ninja` when Make parallelism fights shader Makefile locks. Keep `cache/vulkan_compute.cache` under version control or artifact storage so fresh clones do not pay cold-compile tax.

**Expert** — Cross-compile Windows and verify under Wine when `./linux.sh windows run` is available. Web builds: `./linux.sh web run` and test WebGPU path separately from native Vulkan. For gdb sessions, break on `Pipeline::dispatch_canvas` and `RayCanvas::maybeUpdateCanvas` to correlate host packing with first guest boot.

---

<p align="center"><img src="images/pages/04-11-build-and-run.png" width="100%" alt="Presenter card — Build and Run" /></p>

**Next:** [02-Architecture](02-Architecture)

**AMOURANTH FOREVER** — rose-gold on the cover; Big Grin in the die; honest grep underneath.