# System

**Quiet pencils**: a calm coloring book for the browser. iPad first, also iPhone and desktop. Plain HTML, CSS and JavaScript, with no build step and no server.

## Files
- `index.html`: the whole app (layout, coloring, sound, saving).
- `art/pictures.js`: page size (1182 x 1682), the 19 pencils, and the picture list in shelf order.
- `art/<id>.js`: one picture (outlines, area map, reference color per area). Loaded when opened.
- `art/<id>.jpg`: shelf thumbnail.
- `tools/scenes.js`: the 8 drawn scenes, as closed shapes.
- `tools/render_scenes.js`, then `tools/build_scenes.py`: turn scenes into `art/` files.
- `tools/1_trace.py`, then `tools/2_build_art.py`: turn a photo into a picture. Corners, gap lines and colors are set by hand for the castle.

## How it works
- **Areas:** every pixel has an area number. Drag shades only inside the area where the stroke began. Tap fills that area with an animated scribble.
- **Pencil look:** color is laid on a random paper grain. The reference picture is drawn with the same pencils. Tapping it picks that pencil.
- **Input:** one finger colors, two fingers zoom and pan. Apple Pencil uses pressure. Touch is ignored for coloring for 15 s after the Pencil was used (palm rejection).
- **Sound:** made live with Web Audio, no recordings. Settings are in `TUNES` and `NOTES`. Sound is unlocked at the end of a touch, and set as media playback so iOS silent mode should not mute it.
- **Languages:** all words are in `WORDS` (`en`, `th`) in `index.html`. Picture titles are in `art/pictures.js`. Elements with `data-t` get their text from there.
- **Welcome panel:** `askSound(true)` runs on every opening. The speaker button opens the same panel.
- **Saving:** coloring is in IndexedDB (`quiet-pencils`, one entry per picture id). Last pencil, sound, language and picture are in localStorage. This is per browser and does not sync.

## Add a picture
1. Add a scene to `tools/scenes.js`.
2. In an empty work folder, run `render_scenes.js`, then `build_scenes.py` (usage is at the top of each file).
3. Add its id, English title and Thai title to `art/pictures.js`.

Never rename a picture id: saved coloring depends on it. Keep pencil order, and add new pencils at the end: pictures store pencil numbers.

## Where it lives
- GitHub, branch `main` (public).
- A private Claude artifact, updated separately. A push does not update it: https://claude.ai/artifact/KHLxv7s7WDWN7mKGQDXExQ
