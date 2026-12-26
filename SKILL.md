---
name: env-upgrade-pipeline
description: >-
  Enforces a strict 5-stage layered upgrade pipeline whenever building, polishing,
  or upgrading a Blender asset (trees, rocks, buildings, water) or a Roblox Studio
  map/environment. Use when the user asks to create, refine, upgrade, de-blockify,
  or polish 3D environment assets, props, terrain, water, lighting, or full Roblox
  scenes so work progresses cleanly stage-by-stage from geometry to final finish
  with bold, clean, non-neon aesthetics optimized for Roblox Studio export.
---

# Environment Upgrade Pipeline (5-Stage)

Follow this strict, layered 5-stage pipeline whenever building, polishing, or upgrading a Blender asset (`trees`, `rocks`, `buildings`, `water`, props) or a Roblox Studio map/environment. Never try to apply all five stages in one giant edit, and never leave blocky placeholders in a final pass.

## Style & Export Constraints

- **Aesthetic**: Clean, bold, readable, **non-neon** visuals.
- **No shortcuts in final passes**: No flat solid-color primitives, plain spheres-on-cylinders trees, bare box buildings, flat cliff slabs, or repetitive identical clones.
- **Roblox-ready pipeline**: Keep geometry, UVs, textures, and materials optimized for clean export (`Blender Geometry/PBR -> clean FBX/GLB -> Roblox Studio`).
  - Applied transforms/scale, clean outward-facing normals, sensible triangle budgets.
  - Bake procedural Blender shaders to PBR texture maps (`albedo`/`ColorMap`, `roughness`/`RoughnessMap`, `normal`/`NormalMap`) before FBX/GLB export so look-dev survives import.
- **Respect sibling skills** when present: compose with `roblox-map` (greybox layout/proving), `roblox-3d-model` (mesh generation/baking), `roblox-texture-gen` (tileable textures), and `roblox-vfx` (particle kits/beams) instead of reinventing them.

---

## Mandatory Workflow When Triggered

Execute these three steps before making any destructive or broad scene edits:

1. **Inspect First**
   - Inspect the active Blender scene (via `blender-mcp`: `get_scene_info`, `look`), Roblox Studio place (via `Roblox_Studio` MCP: `search_game_tree`, `inspect_instance`, `screen_capture`), and/or relevant local scripts/assets.
   - Audit every asset/area against Stages 1–5 and flag what is `Missing`, `Blocky`, `Partial`, or `Done`.

2. **Propose a Short Stage-by-Stage Plan**
   - Present a concise upgrade plan before editing:

     | Stage | Current Status | Planned Upgrade | Target Assets |
     | :--- | :--- | :--- | :--- |
     | 1 — Form & Structure | Missing / Blocky / Partial / Done | ... | ... |
     | 2 — Density & Surface | ... | ... | ... |
     | 3 — Grounding | ... | ... | ... |
     | 4 — Light, Water & Atmosphere | ... | ... | ... |
     | 5 — Motion & Final Finish | ... | ... | ... |

   - If any stage is already complete, state why and start at the earliest incomplete stage.

3. **Apply Cleanly Stage by Stage**
   - Execute **one stage at a time**, in strict numerical order (`1 -> 2 -> 3 -> 4 -> 5`).
   - Verify the result after each stage (visual capture via `look` / `screen_capture`, plus geometry/console checks as appropriate) and summarize what changed so the user can inspect before proceeding to the next stage.
   - Pause between stages when the user asks to review, or if a stage requires a design call.

---

## The 5-Stage Pipeline

### Stage 1 — Form & Structure (Geometry)

Build believable silhouettes and modular construction before touching shaders, scattering, or lights.

- **Trees**:
  - Use branching structures (space colonization, recursive branching, or layered curve/tapered branch hierarchies) with clustered foliage cards or leaf meshes.
  - **Never** use plain spheres, icospheres, or smooth cones on bare cylinders.
  - Break up trunk bases with roots/flare and vary canopy silhouette asymmetry.
- **Rocks & Terrain**:
  - Use layered noise displacement (e.g., Voronoi/fractal noise) and sculpted silhouette breaks, overhangs, strata, or bevelled rock clusters instead of flat cliff blocks or boxy terrain walls.
  - Mix large anchor boulders with medium transition rocks so slopes step naturally.
- **Structures & Props**:
  - Use procedural/modular modeling and shape grammar: distinct roof tiers/eaves, rafters/beams, corner trims, recessed frames, sill overhangs, and piece-by-piece stone/brick masonry instead of single extruded boxes.
  - Ensure silhouettes read cleanly from gameplay distance and close-up.
  - **Structural contact & zero light leaks**: Always snap roof assemblies, lintels, eaves, and caps **directly onto** pillar tops and walls, extending posts slightly **inside** roof undersides and adding solid underside soffits/gables whenever stepped slats or hollow overhangs could leak sky light.

**Stage 1 Exit Check**:
- Silhouettes read well in flat clay/grey shading without textures.
- **Close-up structural contact check**: inspect doorways, eaves, and pillar-to-roof joints from low eye-level angles to confirm zero floating parts or sky-light gaps.
- Transforms applied, normals outward, no floating major forms, triangle count reasonable for Roblox export.

---

### Stage 2 — Density & Surface (Scattering & Materials)

Eliminate sterile surfaces and copy-paste repetition.

- **Foliage & Props (Instancing & Variation)**:
  - Scatter foliage clusters, grasses, pebbles, and small props using instancing with **scale, rotation, and tint variation** so no two neighboring assets look identical.
  - Cluster naturally around bases, walls, ridges, and paths rather than scattering on a uniform grid.
  - **Raycast-snap & terrain preference rule**: Always raycast straight down from above each plant onto the **terrain surface only** (ignoring water, props, and other foliage) using a **multi-point footprint check** (center + perimeter corners). Align each plant's **bottom-center pivot** directly to the lowest footprint hit point sunk slightly (`0.08–0.12` studs) so zero edge overhangs or floats on slopes. Strictly **exclude riverbeds, dry lakebeds, water zones, and steep sloped edges** from grass and ferns, and remove any underground strays beneath cutaway edges. **Never spawn flat moss/dirt base discs or pads under foliage on sloped terrain**—they overhang slopes and look broken. Add a **darker-green root AO gradient** in the bottom ~15% of grass blades for soft natural grounding.
  - **Roblox Terrain preference**: For natural outdoor maps and riverbanks in Roblox Studio, prefer **Roblox Smooth Terrain** (painting `Grass`, `LeafyGrass`, `Mud`, `Rock`, and optional `Terrain.Decoration`) over flat mesh slabs so grass blends naturally into the ground without floating edges.
- **Surfaces & PBR**:
  - Apply procedural textures and/or PBR map sets (`albedo`, `roughness`, `normal`).
  - Use **moss/height/slope blending** on rocks and cliffs (e.g., upward-facing moss/grass tint, darker damp base).
  - Add **per-tile / per-plank color and roughness variation** on roofs, stone paths, and timber walls.
  - **Roblox note**: Use `SurfaceAppearance` (baked ColorMap, RoughnessMap, NormalMap), `MaterialVariant`, and restrained per-instance tinting. Keep colors rich and natural, never garish/neon.
  - **Clean stylized painterly foliage & petal rule**: **Never** use noisy photo/speckled leaf textures, Roblox's built-in `LeafyGrass`/`Grass` material overlays, or flat untextured plastic on stylized foliage/petals. Use **clean hand-painted textures** (layered painterly brushstrokes + crisp veins).
    - **No `(0, 0, 0, 0)` alpha backgrounds**: Always pad/bleed transparent pixels in foliage/grass/petal PNGs to the matching **mid-tone RGB with `alpha = 0`** (e.g., `(64, 138, 62, 0)` for leaves/grass, `(248, 178, 200, 0)` for sakura petals) so Roblox mipmapping never creates black outlines.
    - **Never use `SurfaceAppearance.AlphaMode = Transparency` on overlapping foliage/grass cards**: It causes severe depth-sorting flicker in Roblox. Prefer **curved 3D low-poly blade geometry** with an opaque painted gradient texture (`Transparency = 0`), or apply the padded cutout PNG directly to `MeshPart.TextureID` with `Transparency = 0`, offsetting overlapping card layers slightly so no two faces are coplanar (zero Z-fighting).
    - **Never** leave default circular particle sprites (`sparkles_main.dds`, spheres, orbs) for petals or leaves—always bind a padded shaped petal/leaf RGBA texture. Keep rock and wood surfaces crisp and matte without muddy low-res compression.

**Stage 2 Exit Check**:
- No two adjacent trees/rocks/tiles look identically cloned.
- Roughness breaks up specular highlights (matte stone/bark/leaves vs. subtle sheen on wet stone/metal/tile).
- **Foliage crispness check**: zoom in close on ground ferns, grass, moss caps, and tree canopy to confirm zero muddy speckled overlays or stretched textures.

---

### Stage 3 — Grounding (Shadows & Contact)

Anchor every element visually into the world so nothing feels pasted on or floating.

- **Contact & Crevice AO**:
  - Apply Ambient Occlusion (AO) in crevices, rooflines, under eaves, and object-to-ground contact points.
  - In Blender: bake AO into textures/vertex colors where helpful for Roblox, and enable AO nodes/passes for previews.
  - In Roblox: combine grounded placement (slight intentional embed for rocks/roots/posts), subtle baked AO in PBR albedo, and dark soft ground-contact gradients/decals only where geometry shadows miss.
- **Shadow Tuning**:
  - Tune shadow mapping and soft shadows for clear depth separation without crushed black artifacts or harsh jagged acne.
  - In Roblox: balance `Lighting.ShadowSoftness`, `EnvironmentDiffuseScale`, `EnvironmentSpecularScale`, `Ambient` / `OutdoorAmbient`, and compatible lighting technology (`Future` or `ShadowMap`) so shadow areas retain cool/warm readable bounce instead of dead black.

**Stage 3 Exit Check**:
- Assets look physically seated on terrain and floors from low and high angles.
- Shadows define form cleanly with zero harsh black holes or z-fighting contact seams.

---

### Stage 4 — Light, Water & Atmosphere

Establish focal hierarchy, depth, and mood—while staying restrained and non-neon.

- **Water**:
  - Use moving water visuals: layered ripples/normal scrolling, shoreline/waterfall **foam**, refractive/transparent depth gradient (shallow clear to deeper tinted), planar/environment reflections, and **caustics** where supported.
  - In Blender: animated normal/noise shaders, volume absorption for depth, fresnel reflection.
  - In Roblox: smooth terrain water or custom water meshes with dual-scrolling normal/foam layers, transparency/depth tinting, and animated caustic/foam textures or decals where native refraction/caustics are unavailable.
- **Lighting**:
  - Use strong **focal lighting** that guides the eye to landmarks/key areas (e.g., golden-hour or blue-hour warm-vs-cool contrast).
  - Use warm emissive accents on windows, lanterns, braziers, or doorways (restrained intensity—inviting glow, never neon bloom bombs).
  - Add **translucency / subsurface feel** on thin surfaces like leaves, foliage cards, cloth banners, and paper lanterns/screens.
- **Atmosphere**:
  - Add subtle volumetric light/sunbeams (god rays through canopy/arches) and layered valley, shore, or waterfall mist using soft low-opacity planes/beams/`Atmosphere` haze.

**Stage 4 Exit Check**:
- Clear visual focal point reads immediately in the establishing screenshot.
- Water feels alive with depth and edge foam.
- Mist and sunbeams soften distance without washing out foreground contrast.

---

### Stage 5 — Motion & Final Finish

Bring the environment to life subtly and unify the final image.

- **Secondary Motion**:
  - Add gentle, non-distracting motion: cloth/banners swaying in wind, swaying foliage/grass, animated waterfall spray, drifting petals/leaves/fireflies, and slow chimney smoke or warm steam.
  - In Blender: shape keys, simple armature/modifiers, or lightweight particle setups.
  - In Roblox: vertex/pivot sway scripts (keep lightweight/client-side), `Beam`/`ParticleEmitter` for spray/petals/smoke/fireflies, and `TweenService` or CFrame sine sway for hanging lanterns/banners.
- **Post-Processing**:
  - Apply **restrained bloom** targeted **only** at warm emissives (lanterns, windows, sun glint)—never on albedo, sky haze, or foliage.
  - Apply **unified color grading** (`ColorCorrectionEffect` / compositor grading) to tie shadows, midtones, and highlights into one cohesive, clean, bold palette.

**Stage 5 Exit Check**:
- Motion is readable in live view/preview without jitter or visual noise.
- Bloom touches only intentional emissives; palette feels unified and non-neon.
- Final Roblox export/runtime sanity check (no broken texture links, no console errors, clean framerate/part budget).

---

## Non-Negotiable Rules

1. **Order matters**: Do not skip to lighting or bloom to hide Stage 1 boxy geometry or Stage 2 flat materials.
2. **Never batch-hide work**: Apply and verify one stage at a time so the user can inspect progress.
3. **Export fidelity**: Remember the target is Roblox Studio. Do not rely exclusively on unexportable Blender-only shader tricks without noting or providing a baked/Studio-equivalent path.
4. **Stay non-neon**: Bold contrast and saturation are good; glowing plastic neon outlines and over-bloomed white-out lights are not.
5. **Verify structural contact & overlap**: Never leave floating roofs, disconnected pillars, hollow eave gaps, or sky leaks—snap roofs onto pillar tops, extend posts into undersides, and add solid soffit/gable liners where needed.
6. **No `(0, 0, 0, 0)` alpha bleed & zero `SurfaceAppearance` foliage flicker**: Always pad transparent RGB on foliage/grass/petal PNGs to the matching mid-tone color (alpha `0`) so mipmapping never draws black borders. Never use `SurfaceAppearance.AlphaMode = Transparency` on overlapping foliage/grass cards—use curved 3D blade geometry with opaque painted textures (`Transparency = 0`) or padded `MeshPart.TextureID` with non-coplanar offsets, and never use default circular particle sprites for petals or leaves.
7. **Raycast-snap foliage (no flat base pads) & Smooth Terrain preference**: Always raycast-snap individual foliage prototypes onto terrain only with a multi-point footprint check, sinking bottom-center pivots `0.08–0.12` studs below the lowest corner hit and excluding riverbeds, water zones, and steep slope edges. Never spawn flat moss/dirt discs under grass tufts on sloped terrain. For natural outdoor maps and riverbanks in Roblox Studio, prefer **Roblox Smooth Terrain** (painted `Grass`, `LeafyGrass`, `Mud`, `Rock`, optional `Terrain.Decoration`) over flat mesh slabs so foliage blends naturally without floating edges.
