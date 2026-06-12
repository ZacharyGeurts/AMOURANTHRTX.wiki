# ELLIE — Logging, Apocalypse Handling & The Sealed Clock

Robust, categorized logging with full source location, inspired by Ellie Fier.

"Debugging becomes a breeze."

## Key Features

- Categories: SUCCESS, INFO, ERROR, FATAL, AMOURANTH, etc.
- `LOG_XXX_CAT("TAG", "fmt {}", args)` — includes file:line:function
- Windows minidump support on crash
- Signal handlers (apocalypse handler) on Linux
- Beautiful periodic status blocks from RayCanvas

## The TotalTime Monolith (Security Core)

```cpp
struct TotalTime { ... };
```

- Singleton with entropy + verify (abort on corruption)
- `genesis_` at construction
- `seal()` called on first frame: freezes raw seconds/us into atomics
- After seal: `seconds()` / `us()` return the locked snapshot (session epoch)
- Used for deterministic "t+" in logs and for guarding time against tampering

This is a major part of the "4-slot const-expr" zero-cost security model: time is locked at the beginning of the run. Combined with guarded camera/input/memory via the `rtx()` singleton, unauthorized changes abort hard.

## Design

- "Stable yet fragile" — better to die loudly than continue in a corrupted state.
- All important engine messages go through ELLIE.
- Captain Amouranth / Captain Ellie branding in the big status dumps.

See also: [RayCanvas](RayCanvas) (the 5s log), [Navigator](Navigator) (install + startup), sub-micron security notes in the main README.

AMOURANTH FOREVER 💖