---
name: edit
description: Edit a long YouTube video (or a reel) in code from the creator's voiceover - word screens, website and app screens with markers, b-roll, GIFs and memes, versus cards, bars, gauges, flows, node diagrams, maps, re-created chats and terminals - in their own design system, rendered with HyperFrames. Use when the creator says "edit this video", "make the edit", "build the video", or drops a voiceover and assets for a new video.
---

# Edit a video

Use [15 · Ember iris](../motion-frames-explainer/references/videos/15-ember-iris.md) as the primary motion graphics reference for Adam, After Effects–style graphics, kinetic type and animated UI. Apply it to motion passages first unless the brief specifies a different treatment. Cut through an occluding disc, glyph or button. Verify the incoming anchor, settled caption contrast, card motion and sound alignment on both sides.

For general editorial work and non-character AI videos, read [14 · Ink and ivory](../motion-frames-explainer/references/videos/14-ink-and-ivory.md) and [10 · Obsidian grid](../motion-frames-explainer/references/videos/10-obsidian-blueprint-code-reel.md). Use `14` as the all-time primary editorial treatment and `10` for the quieter dark interface version. The selected treatment takes priority over generic timing and screen defaults below. Keep speech intact and the active word readable through every mask.

Use the shared [editorial direction](../video-editing/references/style.md) for every project. Plan a stable caption region, a slightly bold base (`600–700`) for `14` or a lighter weight (`300–400`) for `10`, selective *italic* or single-accent color emphasis, and timed cinematic entry, hold and exit for each phrase. Preserve exact wording. For video adaptations of posts use [Microblogs](../microblogs/SKILL.md). For reference-driven edits map shots and text separately with [the scene protocol](../video-editing/references/scenes.md).

Engine: [HyperFrames](https://github.com/heygen-com/hyperframes) (HTML → MP4, run with `npx hyperframes`). The kit in `tools/edit_kit/` writes the HyperFrames project; you never hand-write the HTML. HyperFrames and its own skills are installed by the creator from the source ([github.com/heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)); this kit never installs them. If `npx hyperframes` or its skills are missing, stop and send the creator to that link. With earshot installed, use it to pick sound effects and check the final mix.

## Before anything
1. **Design system check.** If `brand/design.json` doesn't exist, first look for a brand they already made elsewhere in the project (the "find a brand they already made" steps in the `design-system` skill). If one is found, import it and carry on with the edit; never ask them to do the grill again. For a premium or technical reference edit with no brand file, apply the selected saved reference (`14` or `10`) as the project style and continue. Only for other projects with no guidance, suggest a design system before editing: *"You don't have a design system yet, so this edit would use the kit's neutral default look (off-white, black text, one blue accent). Want to build yours first? It takes about 10 minutes and every video after uses it."* Then:
   - **Yes** → run the `design-system` skill, then come back to the edit.
   - **No** → edit in the neutral default (`build.py` uses it automatically) and remind them once at the end that `build my design system` makes it theirs.
   With a design system, every colour and font comes from it.
   Check `sfx/` has a file for each sound the shots use; if some are missing, tell the creator before building (the edit would have no sound there).
2. Read the script and ask what's unclear (which screen a line means, which file, what text). Never guess: ask with options.
3. Gather the assets with the creator: screenshots and screen recordings of the real thing they talk about, b-roll, GIFs, logos. If a folder has nothing fitting, say what to search for or record. Only use files they have the rights to.

## Steps
1. `python tools/edit_kit/new_video.py videos/<name>` → put the voiceover in `audio/voice.mp3`, files in `assets/`.
2. Word timings: `cd videos/<name>/audio && python ../../../tools/transcribe.py voice.mp3 ../script.txt`, then `python ../../../tools/tighten.py` (cuts long pauses, evens loudness).
3. Write `videos/<name>/shots.py`: one shot per visual change, kinds and options in `tools/edit_kit/KINDS.md`.
4. `python tools/edit_kit/build.py videos/<name>`: read its warnings and fix them.
5. **Beat plan first:** `python tools/edit_kit/storyboard.py videos/<name>` and show the creator `storyboard/storyboard.jpg` (one still per shot with its words). Wait for their go. Change shots they flag, rebuild, show again.
6. Render: `cd videos/<name>/project && npx hyperframes check && npx hyperframes render . -o ../renders/<name>_v01.mp4`. Never overwrite a render: bump v02, v03.
7. **Mandatory Post-Render Quality Gate (`> 9.00 / 10` — Before Showing User):**
   - Run scene detection (`ffmpeg -i <render.mp4> -vf "select='gt(scene,0.25)',showinfo" -f null -`) vs your planned cuts so no unplanned cuts slip in.
   - Run `python ../video-editing/scripts/inspect_video.py videos/<name>/renders/<name>_v01.mp4 videos/<name>/review` (and optionally `analyze_video.py --extract-cuts` / `shorts_audit.py` for vertical Shorts) and inspect `frame_0000` plus frames `±0.06 s` at **every** cut and source-clip edge (not just a 1 fps contact sheet) to catch OBS/pop-ups, taskbars, browser chrome, or white frames.
   - Grab a frame on **every** boxed text, labeled diagram, and highlight/marker to verify exact coordinates, zero overlaps, text fits centered in its box, mobile readability (`>= 2.6%` short side / legible at `360px`), and platform safe areas (`y <= 760` on 1080p YouTube; verify platform overlay for vertical Shorts).
   - Run `python tools/edit_kit/final_check.py videos/<name> videos/<name>/renders/<name>_v01.mp4` (re-transcribes the render: no sound may hide a word; prints loudness). Fix and re-render.
   - Apply the shared [frame review and /10 rubric](../video-editing/references/quality.txt) to the encoded result and run `python ../video-editing/scripts/score.py videos/<name>/review/review.json --require-pass videos/<name>/renders/<name>_v01.mp4`. Check every styled word visually, including the earliest and latest animation frames. Report actual coverage, timecoded repairs and unresolved issues. Review it yourself and show the video **only after PASS with an unrounded overall score strictly above `9/10` (`9.01+`) and `can_show_video=true`**. Keep any other render internal, fix or verify it, and repeat the complete review.

## Default rules (the creator can change any of them in brand/design.md)
**Pace and structure**
- Something new on screen every 2-3 s. No dead time, no shot over ~4.5 s unless it's a screen recording that shows an action.
- Show the first real result or payoff by ~0:15. Keep drawn explainer scenes short (under ~3 s) and hand over to real visuals or recordings.
- Don't repeat the same block (e.g. text chips) line after line; vary per beat. No chip-only screens on an empty background.
- A new beat in the voice gets a new visual. Reveals wait for the voice: every graphic lands on its word (the kit snaps to word onsets).
- Visuals are literal: show the exact thing the line says (the real page, the real app, the real number). Only real names, dates and numbers on screen.
- On-screen text uses the creator's exact script words, never a paraphrase. Big-word screens are rare (3-4 per video).
- The hook shows the result or the problem in the first seconds. No intro card.

**Layout and clean frames**
- Nothing overlaps: no text, label, or icon may sit on top of or under another element (a node, line, card, cursor, or frame edge). Leave clear space around every label.
- Text always fits its box, centered: every label, pill, button, and card holds its whole text with even padding. Size boxes from the text, never a fixed width that text can outgrow.
- For landscape YouTube edits keep text above the bottom 30% of the frame (`y <= 760` on 1920×1080) so the YouTube player bar never covers it. For vertical Shorts verify the actual platform overlay, including the right-side buttons, title and bottom bar.
- Never show taskbars, OBS/Snipping Tool pop-ups, account choosers, emails, or bookmarks bars. Crop browser chrome off.

**Screens**
- Show whole windows, not tight crops. One smooth zoom in, hold, zoom out per shot, never slow drifting zooms.
- No zoom unless it lands on the exact prompt, button, or text being said (and keep the whole target in frame).
- Screenshots stay still unless a move is planned.
- One marker per screen, only on the exact thing the line names.
- Mix framed and full screen: framed when an action must read, full screen for mood.

**B-roll, GIFs, memes**
- Keep full-screen b-roll free of decorative overlays. Maintain required speech captions through b-roll, using an unobstructed position. Give separate titles their own shot when needed.
- B-roll full screen unless the quality suffers. The same clip at most twice per video (another angle counts as new).
- GIFs sit straight (no 3D tilt). Never stretch a short GIF to fill a slot: chain another one.
- Captions under memes use the creator's words.

**Explainers**
- Never the same chart type in two shots in a row. Bars and meters: real numbers only.
- Diagrams show only what the line says; one idea per diagram.
- Maps: the hub shows the whole video with the current item in focus; give other levels their own layout (flow, nodes).

**Sound**
- Follow the music rule in `brand/design.md`.
- A sound only where something visibly changes, under the voice, one at a time, never stacked (the kit enforces a 0.35 s gap). Only the creator's own files in `sfx/` (names: click, whoosh, pop, ding, typing, error, hit, boom, scratch).

**Never**
- Flashy preset transitions (spins, glitches, star wipes), shaky cam, flashing, more than one animated element entering at once.
- Clips cut from another creator's video.

## After the creator's notes
Write each note they give as a dated rule in `brand/design.md` (so the next edit starts with it), then rebuild only what changed.
