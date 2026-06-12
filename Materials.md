# Materials — 256-Slot Layered PBR Library

A compile-time generated library of advanced layered materials that the distance fields can index into.

## Core Structures

**MaterialLayer** (alignas 16)
- Base color + emissive
- Metallic, roughness, specular, IOR
- Transmission + transmission roughness
- Thin film (with nanometer thickness)
- Subsurface scattering (color + radius)
- Clearcoat, fuzz, anisotropy, retroreflection, specular haze
- Procedural flags + scale/strength/seed
- Texture IDs for albedo, normal, roughness, metallic, emissive, thin-film mask

**Material**
- Up to 5 layers with per-layer blend factors.

## Compile-Time Generation

`MaterialDefs[256]` (easy to edit) → `generateMaterial()` → `constexpr std::array<Material, 256> AllMaterials`

The entire library is baked at compile time and uploaded once as a storage buffer. No runtime material creation cost.

## Usage in the Fields

In CANVAS.comp (or the ray closest-hit) you simply index the library by the materialIndex carried in the primitive or hit. Layer blending and flag-driven feature evaluation happen inside the field marcher or ray shader.

The Amouranth character is a masterclass: denim jorts, vivid red-pink V-neck with torso + boobs + V-neck + both quad bulges, felt+leather hat, hair, skin with subsurface — all multi-layer + thin-film + jiggle animation driven by the SDF, using slots from this library.

## Philosophy

Materials are data, not shader code. Change a definition, rebuild (or hot-swap the buffer in the future), and every canvas that touches that slot instantly gets the new surface behavior. Perfect for sub-micron field work where tiny material differences become visible at microscopic scale.

See: [CANVAS.comp](CANVAS.comp), [Pipeline](Pipeline) (the binding), [RayCanvas](RayCanvas), [OptionsMenu](OptionsMenu) (many material-influencing post and world params).

AMOURANTH FOREVER 💖