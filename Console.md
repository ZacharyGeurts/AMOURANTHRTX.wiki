# Console & Observability

Rich, categorized observability is provided by ELLIE (file:line:function + beautiful periodic status blocks).

A minimal in-engine console surface may exist for future debug commands, but the primary “console” today is the set of F-key toggles in RayCanvas combined with the detailed 5-second status dumps.

For the rich standalone debugging & live editing experience, see the ideal future design of the separate **Prompt Terminal** popup window: [Prompt](Prompt). The current implementation lives in `PromptTerminal` (`Navigator/engine/Prompt.hpp`).

All the state of the distance fields, adaptive scale, GPU load, VRAM reality, and analog inputs is visible at a glance while the canvas is walking.

See: [ELLIE](ELLIE), [RayCanvas](RayCanvas), [OptionsMenu](OptionsMenu).

AMOURANTH FOREVER 💖