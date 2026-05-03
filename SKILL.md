---
name: mandala-generator
description: Generate sacred geometry mandala artwork using AI image generation. Use when asked to create mandalas, sacred geometry art, spiritual geometric designs, or meditative visual art. Supports single images and batches with high visual diversity through structured prompt variation engines covering geometry, symmetry, materials, color palettes, and lighting.
---

# Mandala Generator

Generate unique sacred geometry mandala images using the `image_generate` tool with structured prompt variation.

## Quick Generate (Single Image)

1. Run `scripts/generate-prompt.py` to produce a randomized prompt
2. Pass the prompt to `image_generate` with `size: "1024x1024"` and `aspectRatio: "1:1"`

```bash
python3 scripts/generate-prompt.py
```

## Batch Generate

```bash
python3 scripts/generate-prompt.py --count 4 --json
```

Parse the JSON output, then call `image_generate` for each prompt. Use `count: 1` per call for maximum variation.

## Manual Prompt Assembly

If the user requests a specific style, assemble the prompt manually using engines from `references/prompt-engines.md`:

1. **Core backbone** — always include the sacred geometry preamble
2. **Central motif** — pick from: bindu, Sri Yantra, golden spiral, crystalline polyhedron, Merkaba, dark singularity
3. **Symmetry** — select fold order: 3, 4, 5, 6, 8, 10, 12, or 16
4. **Geometry structures** — pick 2-3: Flower of Life, Metatron's Cube, Vesica Piscis, Penrose tiling, Islamic tessellation, spiral arms
5. **Material** — one of: etched stone, gold leaf, neon plasma, glass, ink/parchment, obsidian, holographic, copper patina
6. **Color palette** — one set: Meditative/Cosmic, Ritual/Ancient, Celestial/Ethereal, Organic/Earth, Sacred Fire, Ice Temple, Void
7. **Lighting** — one of: inner radiance, luminous edges, bioluminescent, candlelit, starlight, prismatic
8. **Style finisher** — append one phrase for final character

## Prompt Template

```
Create a spiritually evocative mandala artwork rooted in traditional sacred geometry principles. The composition radiates from a luminous central bindu, expanding outward in concentric harmonic layers. Geometry must be mathematically precise and symmetrically balanced, conveying stillness, cosmic order, and transcendence.

Use {geometry_1} and {geometry_2} as structural foundations. Construct the mandala with {N}-fold radial symmetry, integrating lotus petals, interlocking triangles, star polygons, and recursive fractal filigree.

The central motif is {motif}.

Render using {material}. The palette is {colors} ({palette_name}). Light emerges as {light_behavior}.

The entire piece should feel infinite in detail and scale, as if extending beyond perception — {style_finisher}.
```

## Image Generation Settings

- **Size:** `1024x1024` (square, ideal for mandalas)
- **Aspect ratio:** `1:1`
- **Model:** uses configured `imageGenerationModel` (default: openai/gpt-image-1)

## User Customization

When the user specifies preferences (e.g. "blue and gold", "ancient temple style", "12-fold symmetry"), lock those parameters and randomize the rest. Consult `references/prompt-engines.md` for the full option sets.
