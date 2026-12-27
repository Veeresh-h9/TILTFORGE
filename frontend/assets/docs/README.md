# TILTFORGE — 100 Trials | Asset starter pack
Original proposed game name; name availability not checked.

## Usage
- Godot 4: import GLB geometry, PNG materials and WAV audio. Models are simple vertex-colored meshes; final beveling, UV unwrapping, material hookup and collision setup remain. Use one upright block mesh with a rotation pivot in gameplay; horizontal variants are references. All gameplay rules must be grid-based.
- UI PNGs have alpha and no text; use live Godot labels, nine-patch scaling where appropriate. Icon PNGs are preliminary; review glyphs and controller mappings before release.
- Background JPEGs are 1920 x 1080 and text-free. Fit or crop to mobile safe areas.
- Materials: base color is sRGB; normal, metallic and roughness are data maps. These are generated starter textures, not photographed surfaces.
- Branding crops are from a generated concept sheet and retain white backgrounds/shadows; they require clean transparent masters and app-icon safe-area review before publishing.
- Audio: original procedural synthesis, 44.1 kHz PCM WAV; 32 cues and six 24-second stereo ambient loops. No original Bloxorz audio is copied. Listen and mix in-game before release.
- No executable game, level solver, 100 validated levels, or animation scenes are included. This is the asset preparation phase.

## Actual file counts
- branding: 14
- backgrounds: 12
- materials: 48
- models: 30
- ui/components: 48
- ui/icons: 72
- ui/effects: 8
- audio/sfx: 32
- audio/music: 6
- concepts: 4

## Remaining production assets and tasks
- 100 individually designed, solver-validated level data files and 100 real rendered thumbnails.
- 16 tutorial illustrations/interactive tutorial steps; keyboard keycaps, controller-specific glyphs, accessible control variants.
- Animation definitions: four rolls, fall, landing, goal entry, crack/break, bridge open/close, soft/heavy activation and release, split/merge, restart, loading, level win/fail, stars, pause, menu focus/press, victory. Build these in Godot.
- Remaining effect sprites, particle emitter scenes and shaders. Integrate the eight supplied particle textures.
- Final typography: use licensed fonts installed or obtained separately; no font files included. Suggested families: Rajdhani or Barlow Condensed for headings, Noto Sans for body.
- Store graphics, screenshots and trailer only after gameplay is working; verify app-store requirements, name availability, and platform icons.
- Validate touch, controller, keyboard, performance, audio levels, and color contrast in-game.
- Actual gameplay visuals may differ from generated concept art. Do not treat concept level boards as validated puzzles.
