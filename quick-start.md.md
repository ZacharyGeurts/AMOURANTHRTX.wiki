
# Quick Start

Get AMOURANTHRTX running in under 2 minutes.

## Prerequisites

- **Vulkan 1.4+** compatible GPU and drivers
- **CMake** 3.20+
- **C++17** compiler (GCC/Clang/MSVC)
- Git

## 1. Clone the Repository

```bash
git clone https://github.com/ZacharyGeurts/AMOURANTHRTX
cd AMOURANTHRTX
```

## 2. Build

### Linux / macOS

```bash
chmod +x linux.sh
./linux.sh          # Builds + runs in debug mode
```

### Windows

```powershell
.\windows.ps1
```

Or use your preferred IDE/CMake GUI.

> The first run will automatically download and set up dependencies.

## 3. Run

The default launch command is:

```bash
./linux.sh run
```

This starts the engine with the default canvas.

### Common Launch Commands

| Command                        | Description                              |
|--------------------------------|------------------------------------------|
| `./linux.sh run`               | Normal debug launch                      |
| `./linux.sh dos`               | Install/populate RTX-DOS images          |
| `FIELD_DEBUG=1 ./linux.sh run` | Enable extended Field Die HUD            |
| `./linux.sh --help`            | Show all available options               |

## 4. Basic Controls

| Key          | Action                              |
|--------------|-------------------------------------|
| **F1**       | Toggle adaptive resolution          |
| **F2**       | Toggle hardware ray tracing         |
| **F3**       | Toggle RTXGI (when HWRT is on)      |
| **F4**       | Toggle accumulation / TAA           |
| **F5**       | Toggle tonemapping                  |
| **F6**       | Toggle bloom                        |
| **F7**       | Reset camera                        |
| **F8**       | Fullscreen                          |
| **F11**      | Fullscreen (alternative)            |
| **Alt+Enter**| Fullscreen                          |
| **WASD**     | Move camera                         |
| **Mouse**    | Look around                         |

## 5. Edit the Canvas (The Magic)

The entire visual world lives in one file:

```
Navigator/shaders/compute/CANVAS.comp
```

1. Edit `CANVAS.comp`
2. Rebuild (`./linux.sh` or your build system)
3. The engine hot-reloads or restarts with your changes

You can completely replace the canvas with any of the other `.comp` files in the shaders folder.

## 6. Headless / CI Mode

```bash
AMOURANTHRTX_HEADLESS=1 \
AMOURANTHRTX_MAX_FRAMES=120 \
./build/bin/Linux/AMOURANTHRTX
```

## Next Steps

- Read the [Architecture Overview](architecture.md)
- Explore the [dos/ Layer](dos.md)
- Learn about the [Field Die](field-die.md)
- Check the full [Sidebar](_Sidebar.md) for all pages

---

**Tip:** Run `./linux.sh dos` on first setup so the AmouranthOS desktop and `C:\>` shell are available.

**AMOURANTH FOREVER**