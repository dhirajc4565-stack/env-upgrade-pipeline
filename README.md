# env-upgrade-pipeline

A reusable AI agent skill for building, polishing, and upgrading 3D environment assets in Blender and maps in Roblox Studio using a strict 5-stage layered pipeline.

Designed for clean, bold, non-neon aesthetics that export reliably from Blender (FBX/GLB) into Roblox Studio.

## Repository Contents

```text
env-upgrade-pipeline/
├── SKILL.md                          # Main skill definition and finalized rules
├── README.md                         # Overview, usage, and roadmap
├── .gitignore                        # Local Blender/export/cache ignores
└── scripts/
    └── generate_painted_foliage.py   # Hand-painted foliage, grass, petal, and opaque blade generator
```

## The 5-Stage Pipeline

1. **Form & Structure (Geometry)**
   - Branching tree skeletons with clustered foliage cards (no spheres on cylinders).
   - Displaced, sculpted rocks and terrain strata instead of flat cliff blocks.
   - Modular shape-grammar structures with verified roof-to-pillar contact and zero light leaks.
2. **Density & Surface (Scattering & Materials)**
   - Instanced foliage and props with randomized scale, rotation, and tint variation.
   - Multi-point raycast-snapped placement with bottom-center pivots sunk slightly below the lowest footprint corner, excluding riverbeds, dry lakebeds, water zones, and steep slopes (no flat moss/dirt base pads under grass on slopes).
   - For natural outdoor maps and riverbanks in Roblox Studio, prefer Roblox Smooth Terrain (`Grass`, `LeafyGrass`, `Mud`, `Rock`, optional `Terrain.Decoration`) over flat mesh slabs.
   - Alpha-padded hand-painted textures (mid-tone RGB at alpha `0`, never `(0, 0, 0, 0)`) to prevent black mipmap borders, and curved 3D blade geometry with opaque painted textures or padded `MeshPart.TextureID` rather than `SurfaceAppearance.AlphaMode = Transparency` on overlapping cards.
3. **Grounding (Shadows & Contact)**
   - Crevice and ground-contact Ambient Occlusion (including dark root AO gradients on the bottom 15% of grass blades).
   - Soft shadow tuning for clear depth separation without crushed black artifacts.
4. **Light, Water & Atmosphere**
   - Multi-level moving water with ripples, foam, transparency, and reflections.
   - Golden-hour or blue-hour focal lighting, warm emissive lantern accents, and subtle mist/sunbeams.
5. **Motion & Final Finish**
   - Subtle secondary motion (swaying foliage/banners, waterfall spray, drifting shaped petals, fireflies).
   - Restrained bloom targeted only at warm emissives and unified color grading.

## Usage

### Install the Skill

Copy the `env-upgrade-pipeline` folder into your agent's local skills directory (for example `~/.gemini/config/skills/env-upgrade-pipeline/` in Antigravity or `.agents/skills/env-upgrade-pipeline/` in a workspace).

Once installed, prompt your agent to build or polish a Blender asset or Roblox Studio scene, and it will:

1. Inspect the active scene (Blender MCP, Roblox Studio MCP, or local files) and audit Stages 1-5.
2. Present a short stage-by-stage upgrade plan before editing.
3. Execute and visually verify one stage at a time (`1 -> 2 -> 3 -> 4 -> 5`).

### Generate Hand-Painted Foliage Textures

Requires Python 3 with Pillow (`pip install pillow`):

```bash
python scripts/generate_painted_foliage.py
```

Outputs four PNGs to `./painted_textures/`:

- `painted_foliage_leaf.png` (512x512 leaf cluster, alpha-padded mid-tone green background)
- `painted_grass_tuft.png` (512x512 grass tuft, alpha-padded mid-tone green background)
- `painted_blossom_petal.png` (256x256 notched sakura petal, alpha-padded sakura pink background)
- `painted_blade_opaque.png` (256x256 opaque painterly blade gradient with bottom 15% dark root AO for zero-flicker curved 3D foliage meshes)

## Planned / Next

- Automated Blender-to-Roblox PBR baking and GLB export helper script.
- Reusable Roblox Studio Luau presets for Smooth Terrain conversion, golden-hour/blue-hour lighting, soft shadow defaults, and restrained bloom.
- Additional hand-painted texture generators for reeds, ferns, wildflowers, and water foam/caustics.
- Expanded exit-check checklist for vertex budgets, LODs, and runtime performance in larger maps.
