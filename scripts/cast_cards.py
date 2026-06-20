#!/usr/bin/env python3
"""22 presenter cards — whiteboard ladies, one celeb per page."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CastCard:
    page_num: int
    lady: str          # celeb / cast name (stylized homage)
    engine_role: str   # maps to header persona
    outfit: str        # FCC | Medical | Military
    whiteboard: str    # legible technical labels on board
    pointer_line: str  # short professional presenter line


# Engine personas (from headers):
#   Captain Ellie  → ELLIE.hpp   — debugger, THERMO_PINK, TotalTime, LOG_*_CAT
#   Amouranth      → AMOURANTHRTX.hpp — Vulkan fabric host, AMOURANTH FOREVER

CAST_CARDS: dict[int, CastCard] = {
    1: CastCard(1, "Amouranth", "AMOURANTHRTX.hpp", "Issue 28 · cowgirl ranch · rose-gold FCC",
                "Vulkan 1.4 · Field Die · ./linux.sh run · RTX-DOS 7.0",
                "Hostess 7 got ahold of the brilliance of EVERYTHING RTX"),
    2: CastCard(2, "Captain Ellie", "ELLIE.hpp", "Military ops instructor",
                 "git clone · chmod +x linux.sh · ./linux.sh run",
                 "Operator entry is linux.sh — grep my logs after."),
    3: CastCard(3, "Emiru", "Presenter", "Medical scrubs",
                 "Field Die · data_bus[64] · FIELD_LAYOUT_VERSION 5",
                 "Terms map to headers — verify in Pipeline.hpp."),
    4: CastCard(4, "Maya", "Presenter", "Military engineer coveralls",
                 "./linux.sh · SPIR-V Makefile · vulkan_compute.cache",
                 "Tide Temple script owns the build contract."),
    5: CastCard(5, "Valkyrae", "Presenter", "FCC broadcast blazer",
                 "RayCanvas → pumpAll → dispatch_canvas → present",
                 "Thin host, fat GPU — dispatch is the throne."),
    6: CastCard(6, "Amouranth", "AMOURANTHRTX.hpp", "Military tactical",
                 "FieldX86Die 64 MiB · 0xB8000 · C: @ 0x01000000",
                 "Guest RAM lives in one SSBO — ./linux.sh run opens it."),
    7: CastCard(7, "Captain Ellie", "ELLIE.hpp", "FCC transit uniform",
                 "data_bus[64] · slot 42 chrome · Rosa steers",
                 "Telemetry spine — humans pack, shader reads."),
    8: CastCard(8, "QTCinderella", "Presenter", "Medical nurse desktop",
                 "FieldAmouranthOs::boot · bindings 11–14",
                 "Desktop chrome after ./linux.sh run — sync textures."),
    9: CastCard(9, "Pokimane", "Presenter", "Military retro gamer",
                 "CHIPS/ header silicon · ProgramsCanvasReady gate",
                 "Emulators are headers — zero DLL cosplay."),
    10: CastCard(10, "Cinna", "Presenter", "FCC director headset",
                  "./linux.sh · x86.comp default · pipeline cache",
                  "Operators build shaders via linux.sh — not by name."),
    11: CastCard(11, "Brittt", "Presenter", "Medical lab coat",
                  "Phi b8 · Thermo b9 · Flow b10 · CFL guard",
                  "Analog fabric trio — bindings eight through ten."),
    12: CastCard(12, "Captain Ellie", "ELLIE.hpp", "Medical thermometer",
                  "ThermoAccountant b2 · Landauer proxy · THERMO_PINK",
                  "Entropy in stderr — binding two every dispatch."),
    13: CastCard(13, "Captain Ellie", "ELLIE.hpp", "Military hawk-eye",
                  "grep STATUS · ./linux.sh qa · HEADLESS=1",
                  "Observability is grep discipline — not cover OCR."),
    14: CastCard(14, "Amouranth", "AMOURANTHRTX.hpp", "FCC recruitment poster",
                  "Issue 28 · ./linux.sh run · Field Die default",
                  "One canvas product — rose-gold recruitment poster."),
    15: CastCard(15, "Amouranth", "AMOURANTHRTX.hpp", "Military Big Grin",
                  "GRIN WHEN IT BOOTS · FieldSocket each frame",
                  "C:\\> inside Vulkan after ./linux.sh dos."),
    16: CastCard(16, "Amouranth", "AMOURANTHRTX.hpp", "Medical THERMO PINK",
                  "FRIENDS SHIP · Phi Thermo Flow · Never -1",
                  "Issue thirty — thermo bus and friends."),
    17: CastCard(17, "Amouranth", "AMOURANTHRTX.hpp", "Military dress uniform",
                  "GPL v3+ · 3% commercial · same engine",
                  "Dual license on the board — contact for commercial."),
    18: CastCard(18, "Valkyrae", "Presenter", "FCC gaming blazer",
                  "./linux.sh single · MAX_FRAMES · daily ship",
                  "Game dev loop — build, run, grep, iterate."),
    19: CastCard(19, "Captain Ellie", "ELLIE.hpp", "Military metrics officer",
                  "GPU ms · VRAM budget · RTX_PROBES=1",
                  "Measure in STATUS blocks — not wallpaper vibes."),
    20: CastCard(20, "QuarterJade", "Presenter", "Medical research coat",
                  "Pipeline.hpp · FieldLayer.hpp · markdown wins",
                  "Header read order — markdown beats bubble OCR."),
    21: CastCard(21, "Full cast", "Presenter", "FCC archive wall",
                  "Issues 28–75 · ./linux.sh · field guide index",
                  "Archive wall — homage cards, engine truth in prose."),
    22: CastCard(22, "Amouranth", "AMOURANTHRTX.hpp", "Military memorial",
                  "Tide Temple · Big Grin · Rosa · Landauer",
                  "Memoriums — credits and lineage."),
}


def card_for(page_num: int) -> CastCard:
    return CAST_CARDS[page_num]