# Architecture Overview

**AMOURANTHRTX — Zero Engine • One Canvas • Full Retro Stack**

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                          AMOURANTHRTX ARCHITECTURE                           ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

### Core System Diagram

```
                     ┌─────────────────────┐
                     │     Host (Navigator)│
                     │  Vulkan + C++ Layer │
                     └──────────┬──────────┘
                                │
                                ▼
                     ┌─────────────────────┐
                     │   FieldSocket       │
                     │ Push Constants      │
                     └──────────┬──────────┘
                                │
                                ▼
╔══════════════════════════════════════════════════════════════════════════════╗
║                          FIELD DIE (FieldX86Die)                             ║
║  ┌──────────────┐  ┌──────────────────┐  ┌──────────────────────────────┐   ║
║  │ x86 Registers│  │ 64 MiB Guest RAM │  │ Page Tables / IDT / Fabric   │   ║
║  └──────────────┘  └──────────────────┘  └──────────────────────────────┘   ║
║                                                                              ║
║                    ┌──────────────────────────────┐                         ║
║                    │        x86.comp Shader       │                         ║
║                    │ (Interpreter + Big Grin HUD) │                         ║
║                    └──────────────────────────────┘                         ║
╚══════════════════════════════════════════════════════════════════════════════╝
                                ▲
                                │
                     ┌──────────┴──────────┐
                     │   Host Assist       │
                     │ FieldX86Emu + CPU   │
                     └─────────────────────┘
```

### Layered "Chip" Stack

```
┌─────────────────────────────────────────────────────────────┐
│  SDF Canvas (Amouranth Character + World)                   │
├─────────────────────────────────────────────────────────────┤
│  Big Grin HUD + SDF Font                                    │
├─────────────────────────────────────────────────────────────┤
│  VGA Text Mode (0xB8000) + Console                          │
├─────────────────────────────────────────────────────────────┤
│  AmouranthOS / AmmoOS Desktop + Chrome                      │
├─────────────────────────────────────────────────────────────┤
│  RTX-DOS 7.0  (MS-DOS Compatible + Extensions)              │
│     • INT 21h   • FAT   • NES / Old Games Emulation         │
├─────────────────────────────────────────────────────────────┤
│  FieldRtxMemory (512 KB Conventional → 64 MiB Field Die)    │
├─────────────────────────────────────────────────────────────┤
│  RAID / Spill Tier (Overflow Storage)                       │
└─────────────────────────────────────────────────────────────┘
```

### Execution Flow

```
Host → FieldSocket → Field Die → x86.comp (GPU)
                    │
                    ├─→ Big Grin HUD + VGA Text
                    ├─→ AmouranthOS Desktop
                    └─→ SDF Scene (Amouranth Character)
                    
          ←────── Host Assist (when requested)
```

## For Beginners

If you're just getting started, think of AMOURANTHRTX as **one big magic box**. You clone the repo, run `./linux.sh run`, and immediately get a beautiful real-time scene with Amouranth and a working retro computer inside it. Everything you see — the 3D character, the text, the desktop, the games — comes from **one single compute shader file** (`CANVAS.comp`). Edit that file, rebuild, and the whole world changes. The Field Die is the shared memory brain that makes this possible. No complicated setup, no multiple windows — just run and play.

## For Intermediate Users

Once you're comfortable, you start exploring the layers. You can boot RTX-DOS 7.0 with `./linux.sh dos`, get a real `C:\>` prompt, run QBASIC, EDIT, or even old DOS games and NES emulators that live inside the Field Die. You learn how the GPU (`x86.comp`) runs the guest code while the host assists only when needed. You play with toggles (F1–F8), debug flags, and start swapping canvases. The architecture feels like a hybrid emulator + game engine that gives you full control over both the retro guest and the modern SDF visuals.

## For Tidewalkers (Advanced / Core Contributors)

You see the full weave. The **Field Die** is the single source of truth — a massive GPU SSBO containing registers, 64 MiB linear RAM, page tables, and fabric tiles. The Tidewalker walks between host and shader with perfect coherence: direct pointer math into guest RAM, seamless twinsies execution between GPU interpretation and host assist, RAID spill tiers for infinite expansion, and SDF everything (character, font, world). You understand how MS-DOS 7.0, NES emulation, AmouranthOS chrome, and sub-micron SDF rendering all coexist in one unified Vulkan pipeline. This is where the real mastery lives — bending the entire system to your will.

---

**We run the old shit.**  
MS-DOS 7.0, NES cartridges, QBASIC, everything — all living natively inside the Field Die.

**AMOURANTH FOREVER**  
*Sub-micron is the new floor.*