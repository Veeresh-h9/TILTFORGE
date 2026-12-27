# Architecture
Input devices → unified action dispatcher → deterministic grid engine → state result (valid/fall/break/win, bridge mask, split state) → orthographic renderer and animation → event-driven audio/UI → saved records.

The engine models a 1×1×2 block using integer grid anchors and U/X/Z orientations. The full block's footprint must be supported; split cubes track two grid coordinates and active index. Bridges are represented by a bit mask. The BFS state includes both cubes, active index, bridge mask and whether the splitter has been used. It explores the same step function used during gameplay, so validation checks actual runtime rules. State changes only commit after animation. UI locks movement during animation, then permits the next input. Restart invalidates an animation callback using a generation token.

Level records save only best move count, best star rating, and most recent completion time. Unlocking is derived from contiguous completed records. All data is local to the browser origin; no server database required. The app is static and can be served by any ordinary HTTP server. All runtime files are local; optional PWA cache is configured by sw.js.
