#!/usr/bin/env python3
"""
Mandala prompt generator — assembles a unique prompt by sampling
one option from each variation engine.

Usage:
    python3 generate-prompt.py              # single prompt
    python3 generate-prompt.py --count 5    # batch of 5
    python3 generate-prompt.py --json       # JSON output
"""

import argparse
import json
import random
import sys

# ── Variation Engines ──

CENTRAL_MOTIFS = [
    "a pure luminous bindu (minimalist void point)",
    "a Sri Yantra of nested interlocking triangles",
    "a rotating golden spiral radiating outward",
    "a crystalline polyhedron core with faceted surfaces",
    "a star tetrahedron (Merkaba) of dual interlocking tetrahedra",
    "an empty dark singularity pulling light inward",
]

SYMMETRY_ORDERS = [3, 4, 5, 6, 8, 10, 12, 16]

GEOMETRY_STRUCTURES = [
    "Flower of Life lattice",
    "Metatron's Cube overlay",
    "Vesica Piscis intersections",
    "Penrose-style tiling",
    "Islamic star tessellation",
    "logarithmic spiral arms",
    "Sri Yantra triangulation",
    "golden ratio rectangles",
]

MATERIALS = [
    "etched stone relief",
    "gold leaf on matte black",
    "glowing neon plasma lines",
    "translucent glass with refraction",
    "ink on aged parchment",
    "polished obsidian with light etching",
    "holographic diffraction surface",
    "copper patina on weathered bronze",
]

COLOR_PALETTES = {
    "Meditative / Cosmic": "indigo, gold, white, and teal",
    "Ritual / Ancient": "saffron, crimson, charcoal, and ash",
    "Celestial / Ethereal": "violet, silver, and midnight blue",
    "Organic / Earth": "moss green, clay red, ochre, and sand",
    "Sacred Fire": "deep amber, vermillion, burnt orange, and black",
    "Ice Temple": "pale cyan, frost white, steel blue, and crystal",
    "Void": "pure black with ultraviolet accents and deep purple",
}

LIGHT_BEHAVIORS = [
    "inner radiance — a soft glow emanating from the center",
    "high-contrast luminous edges with sharp glowing outlines",
    "bioluminescent diffusion like deep-sea organisms",
    "candlelit warmth with flickering amber atmosphere",
    "cold starlight emission — distant, crisp, cosmic",
    "prismatic refraction splitting light into spectral colors",
]

STYLE_FINISHERS = [
    "as if carved into an ancient temple ceiling",
    "glowing like deep-sea bioluminescence",
    "rendered in ultra-clean vector precision",
    "weathered and eroded by time",
    "fractalized beyond physical reality",
    "shimmering with holographic interference",
    "engraved with microscopic sacred inscriptions",
    "floating in the void of deep space",
    "illuminated by a single ceremonial flame",
    "crystallized in eternal ice",
]


def generate_prompt() -> dict:
    """Generate one mandala prompt with full parameter set."""
    motif = random.choice(CENTRAL_MOTIFS)
    symmetry = random.choice(SYMMETRY_ORDERS)
    geometries = random.sample(GEOMETRY_STRUCTURES, k=random.randint(2, 3))
    material = random.choice(MATERIALS)
    palette_name, palette_colors = random.choice(list(COLOR_PALETTES.items()))
    light = random.choice(LIGHT_BEHAVIORS)
    finisher = random.choice(STYLE_FINISHERS)

    prompt = (
        f"Create a spiritually evocative mandala artwork rooted in traditional "
        f"sacred geometry principles. The composition radiates from a luminous "
        f"central bindu, expanding outward in concentric harmonic layers. "
        f"Geometry must be mathematically precise and symmetrically balanced, "
        f"conveying stillness, cosmic order, and transcendence.\n\n"
        f"Use {' and '.join(geometries)} as structural foundations. "
        f"Construct the mandala with {symmetry}-fold radial symmetry, "
        f"integrating lotus petals, interlocking triangles, star polygons, "
        f"and recursive fractal filigree.\n\n"
        f"The central motif is {motif}.\n\n"
        f"Render using {material}. The palette is {palette_colors} "
        f"({palette_name}). Light emerges as {light}.\n\n"
        f"The entire piece should feel infinite in detail and scale, as if "
        f"extending beyond perception — {finisher}."
    )

    return {
        "prompt": prompt,
        "params": {
            "central_motif": motif,
            "symmetry": f"{symmetry}-fold",
            "geometries": geometries,
            "material": material,
            "palette": palette_name,
            "colors": palette_colors,
            "light": light,
            "finisher": finisher,
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Generate mandala prompts")
    parser.add_argument("--count", type=int, default=1, help="Number of prompts")
    parser.add_argument("--json", action="store_true", help="JSON output")
    args = parser.parse_args()

    results = [generate_prompt() for _ in range(args.count)]

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for i, r in enumerate(results):
            if args.count > 1:
                print(f"═══ Mandala #{i+1} ═══\n")
            print(r["prompt"])
            print(f"\n[Params: {r['params']['symmetry']} | "
                  f"{r['params']['material']} | "
                  f"{r['params']['palette']}]\n")


if __name__ == "__main__":
    main()
