# Session notes

## Open items (read first)
- [ ] Test on a real iPad and iPhone in Safari: drawing, Apple Pencil, palm rejection, sound in silent mode. So far tested only in Chrome at those sizes.
- [ ] Confirm the softer "Soft pencil" sound is gentle enough. The two earlier pencil versions were called too intense.
- [ ] Pick a favorite sound as the default, and remove any not wanted.
- [ ] No way yet to save a finished page as an image.
- [ ] Coloring stays in one browser. Decide whether iPad and iPhone should sync.
- [ ] More pictures (optional).
- [ ] Have a Thai speaker check the wording, including the Thai app name (ดินสอแสนสงบ).
- [ ] README still has only the title.

## 2026-12-25: first version
**Built:** coloring app, 9 pictures, picture picker, 5 sounds plus Off.

**Decisions and why**
- Keep it simple: a page to color beside a finished color version. No scores or timers.
- Drag shades and tap fills, to feel like a real coloring book. Color stays inside the lines.
- iPad is the main device, because it should give the best experience.
- The castle picture came from the owner's photo. The photo is not in the repo because the repo is public and a person is partly visible.
- The other 8 pictures are original drawings. Web pictures were avoided for copyright reasons. The mermaid's colors were changed so she doesn't resemble a known character.
- Plain files with no build step, so it can be hosted anywhere.

**Sound history**
1. Pencil scratch: could hardly be heard.
2. Louder, with an iOS silent mode workaround: too intense.
3. Soft brushing plus a small note: owner asked for water drops or another therapeutic sound.
4. Sound menu with water drops as default: approved, "keep it like that for now".
5. Soft pencil made quieter and deeper. Not yet confirmed.

## Later the same day: welcome panel and Thai
- A welcome panel invites people to pick a sound every time the app opens. It also gives the first tap that iPads need before sound can play.
- English and Thai, switched from the welcome panel or the top bar. First visit follows the device language, then the choice is remembered.
- Pencils redrawn flat and minimal (one color plus a pale band, on a light tray). The shaded wooden ones looked "a bit analog" to the owner.
- Water drops made much quieter, rounder and less frequent: each "bloop" was too strong. Not yet confirmed.
