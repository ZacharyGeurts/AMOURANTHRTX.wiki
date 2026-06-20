#!/usr/bin/env python3
"""22 presenter cards — Three Stooges whiteboard ladies, one celeb per page."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CastCard:
    page_num: int
    lady: str          # celeb / cast name (stylized homage)
    engine_role: str   # maps to header persona
    outfit: str        # FCC | Medical | Military
    whiteboard: str    # what's on the board
    pointer_line: str  # cute presenter quip


# Engine personas (from headers):
#   Captain Ellie  → ELLIE.hpp   — amazing debugger, THERMO_PINK, TotalTime, LOG_*_CAT
#   Amouranth      → AMOURANTHRTX.hpp — Vulkan fabric host, GPU throne, AMOURANTH FOREVER

CAST_CARDS: dict[int, CastCard] = {
    1: CastCard(1, "Amouranth", "AMOURANTHRTX.hpp", "FCC rose-gold blazer",
                "22 pages · navigator_main → dispatch_canvas",
                "Welcome, sweethearts — the engine host speaks first."),
    2: CastCard(2, "Captain Ellie", "ELLIE.hpp", "Military ops instructor",
                 "git clone · ./linux.sh · aos_load splash",
                 "Debugger says: run the ritual, then read my logs."),
    3: CastCard(3, "Emiru", "Presenter", "Medical scrubs cute",
                 "Field Die · data_bus[64] · FIELD_LAYOUT_VERSION",
                 "Terms on the board — not on my outfit."),
    4: CastCard(4, "Maya", "Presenter", "Military engineer coveralls",
                 "./linux.sh · CMake C++23 · vulkan_compute.cache",
                 "Tide Temple builds honest binaries, darling."),
    5: CastCard(5, "Valkyrae", "Presenter", "FCC broadcast blazer",
                 "RayCanvas → pumpAll → dispatch_canvas → present",
                 "Small host, fat GPU — *points with stick*"),
    6: CastCard(6, "Amouranth", "AMOURANTHRTX.hpp", "Military tactical chic",
                 "FieldX86Die 64 MiB · 0xB8000 · C: @ 0x01000000",
                 "Guest RAM is the second brain, honey."),
    7: CastCard(7, "Captain Ellie", "ELLIE.hpp", "FCC transit uniform",
                 "data_bus[64] · Rosa steers · slot 42 desktop",
                 "Humans at the wheel — I grep the slots."),
    8: CastCard(8, "QTCinderella", "Presenter", "Medical nurse desktop",
                 "FieldAmouranthOs::boot · bindings 11–14 chrome",
                 "Start menu true — sync textures first."),
    9: CastCard(9, "Pokimane", "Presenter", "Military retro gamer",
                 "CHIPS/ · insert cart · framebuffer truth",
                 "75 headers, zero DLL cosplay."),
    10: CastCard(10, "Cinna", "Presenter", "FCC director headset",
                  "aos_load → x86.comp hotswap · pipeline cache",
                  "One file rules the whole world."),
    11: CastCard(11, "Brittt", "Presenter", "Medical lab coat pink",
                  "Phi · Thermo · Flow · CFL guard",
                  "Three images, one weave — don't NaN."),
    12: CastCard(12, "Captain Ellie", "ELLIE.hpp", "Medical thermometer pink",
                  "ThermoAccountant binding 2 · Landauer receipt",
                  "Entropy in the log — THERMO_PINK category."),
    13: CastCard(13, "Captain Ellie", "ELLIE.hpp", "Military hawk-eye",
                  "grep STATUS · HEADLESS=1 · RTX_PROBES=1",
                  "Amazing debugger on duty — 3 AM approved."),
    14: CastCard(14, "Amouranth", "AMOURANTHRTX.hpp", "FCC recruitment poster",
                  "Issue 28 · one canvas · Field Die default",
                  "Rose-gold recruits for the Tide Temple."),
    15: CastCard(15, "Amouranth", "AMOURANTHRTX.hpp", "Military Big Grin",
                  "GRIN WHEN IT BOOTS · FieldSocket every frame",
                  "C:\\> inside Vulkan — grin included."),
    16: CastCard(16, "Amouranth", "AMOURANTHRTX.hpp", "Medical THERMO PINK bus",
                  "FRIENDS SHIP · Phi Thermo Flow · Never -1",
                  "Friends ride the bus — numbers stay honest."),
    17: CastCard(17, "Amouranth", "AMOURANTHRTX.hpp", "Military dress uniform",
                  "GPL free · 3% commercial · same engine",
                  "License on the board — hotter than your GPU."),
    18: CastCard(18, "Valkyrae", "Presenter", "FCC gaming blazer",
                  "./linux.sh single · MAX_FRAMES batches",
                  "Ship daily — iterate cute, grep fierce."),
    19: CastCard(19, "Captain Ellie", "ELLIE.hpp", "Military metrics officer",
                  "GPU ms · VRAM · measure not vibes",
                  "ELLIE probes don't lie, sweetheart."),
    20: CastCard(20, "QuarterJade", "Presenter", "Medical research coat",
                  "Pipeline.hpp · FieldLayer.hpp · markdown wins",
                  "Read headers — I'm cute, not cosplay."),
    21: CastCard(21, "Full cast", "Presenter", "FCC archive wall",
                  "Issues 28–75 · every cover whole issue",
                  "The ladies present — homage not likeness."),
    22: CastCard(22, "Amouranth", "AMOURANTHRTX.hpp", "Military memorial",
                  "Tide Temple · Big Grin · Rosa · Landauer",
                  "In memoriam — entropy in the log."),
}


def card_for(page_num: int) -> CastCard:
    return CAST_CARDS[page_num]