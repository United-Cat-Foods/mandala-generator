# Mandala Generator

> Sacred geometry mandala artwork generator — an [OpenClaw](https://openclaw.ai) AgentSkill for AI image generation.

Generate unique, spiritually evocative mandala images using structured prompt variation engines covering geometry, symmetry, materials, color palettes, and lighting.

## Features

- **Single image generation** — randomized prompt from structured engines
- **Batch generation** — up to 4 images with high visual diversity
- **Manual assembly** — lock specific parameters (style, colors, symmetry) and randomize the rest
- **Sacred geometry vocabulary** — Sri Yantra, Flower of Life, Metatron's Cube, Merkaba, Penrose tiling, and more

## Usage

### As an OpenClaw Skill

Install via [ClawHub](https://clawhub.ai):

```bash
clawhub install mandala-generator
```

Then ask your agent:
- "Generate a mandala"
- "Create a batch of 4 mandalas in blue and gold"
- "Make a 12-fold symmetry mandala with ancient temple style"

### Standalone Script

```bash
# Single prompt
python3 scripts/generate-prompt.py

# Batch (JSON output)
python3 scripts/generate-prompt.py --count 4 --json
```

## Structure

```
mandala-generator/
├── SKILL.md                    # OpenClaw skill definition
├── scripts/
│   └── generate-prompt.py      # Prompt variation engine
└── references/
    └── prompt-engines.md       # Full option sets for manual assembly
```

## Prompt Engines

The generator randomizes across:

| Engine | Options |
|--------|---------|
| Central motif | bindu, Sri Yantra, golden spiral, Merkaba, dark singularity |
| Symmetry | 3, 4, 5, 6, 8, 10, 12, 16-fold |
| Geometry | Flower of Life, Metatron's Cube, Vesica Piscis, Penrose tiling, Islamic tessellation |
| Material | etched stone, gold leaf, neon plasma, glass, obsidian, holographic, copper patina |
| Color palettes | Meditative/Cosmic, Ritual/Ancient, Celestial/Ethereal, Sacred Fire, Ice Temple, Void |
| Lighting | inner radiance, bioluminescent, candlelit, starlight, prismatic |

## Requirements

- OpenClaw with `image_generate` tool configured
- OpenAI image generation model (default: `openai/gpt-image-1`) or compatible provider

## License

MIT
