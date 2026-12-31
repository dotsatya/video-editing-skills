# Clean editorial video direction

## Preferences from the creator

Make the video feel professional, refined and uncluttered. Keep a clear subject, intentional negative space and readable text. The creator likes slightly bold text, selective italics, controlled differences in color and animated entrances. Choose where each helps the particular story. Maintain the chosen treatment throughout that video. Use the references to refine placement, rhythm and hierarchy after inspecting them.

## Pick the reference first

Use [15 · Ember iris](../../motion-frames-explainer/references/videos/15-ember-iris.md) as the primary motion graphics reference for Adam, motion frames, kinetic type, After Effects–style transitions and animated UI. Use it for the entire piece when graphics drive the story, or only for the graphic passages within a mixed edit. An explicit brief or brand wins.

| Motion graphics | Primary 15 |
| --- | --- |
| Surface | Black aperture with a pale edge and amber falloff, subtle texture and dark working panels. |
| Type | Reflective heavy capitals for the stress, editorial serif italic for the connecting words, tracked mono for control labels. Try Inter Black, Bodoni Moda Italic and IBM Plex Mono as substitutes. |
| Caption | Build meaningful word groups into preset boxes. Resolve the blur before the reading hold. Keep complete captions separate from shortened display copy. |
| Camera | Frontal holds, shallow perspective for cards and a brief push through a specific opening. Match the new focal point through the cut. |
| Sound | Centered speech, selective rhythmic backing, lift into reveal, a single impact on the break, feedback tick and clean tail. |

### General editorial options

Read [14 · Ink and ivory](../../motion-frames-explainer/references/videos/14-ink-and-ivory.md) and [10 · Obsidian grid](../../motion-frames-explainer/references/videos/10-obsidian-blueprint-code-reel.md). An explicit brief or supplied brand comes first. For a clean premium edit use 14 by default, including dark-only work. Use 10 for the second reference or a restrained dark technical walkthrough. Use the relevant parts for other formats. These choices supersede generic starting suggestions below.

| Choice | Primary 14 | Companion 10 |
| --- | --- | --- |
| Surface | Near-black plum glow. Dotted ivory and a chapter accent when a light surface fits. | Soft charcoal grid, white panels, mint status and violet selection. |
| Type | Try Inter 650–700 with a genuine high-contrast serif italic such as Source Serif 4 Italic. | Try Inter 300–400 with a fine serif italic such as Cormorant Garamond Italic. Thicken for phone legibility. |
| Caption | Brighten prelaid hook words. Then lift each phrase behind a mask and sweep the single accent in about 267 ms. | Reserve line width. Add words individually with a small upward overshoot and return over roughly 230 ms. Dim earlier words slightly. |
| Camera | Stable outer frame, purposeful panel pushes and occasional movement through a 3D scene. | Nearly frontal, short punch through a target, synchronized rows, delicate perspective on inserts. |
| Sound | Voice first, occasional chirp and clear confirmation, no automatic music. | Voice above quiet rhythmic music when authorized, occasional short swish or tap. |

These fonts are practical substitutes. Confirm licenses, shaping, weight and fallback. Inspect a full-size frame, then a phone-size frame with platform overlays. Keep complete spoken captions available separately when headlines condense speech.

For each run record the exact words, line break, chosen weight and italic, color before and after, normalized box, spoken onset, first visible frame, first settled frame, last stable frame, final visible frame, cue and any exception. Use elapsed seconds for timing. For constant frame rate use round(seconds × fps) for each absolute boundary. For variable rate use presentation timestamps. A 267 ms wipe occupies about 8 intervals at 30 fps and 16 at 60 fps.

Test the middle of the sweep, where an early ink change can erase characters on dark backgrounds. Use two aligned copies with complementary masks and invert only covered glyphs. Test the lightest stroke and darkest patch, step dots, values, visual proof and handoff at phone size. Record specific repairs in the review.

## Starting choices when measurements are missing

All values below are adjustable design suggestions. They are defaults for testing on the actual footage. Record any actual measurements separately with a source ID, timestamp and confidence.

### Picture and space

- For a vertical Short start with 9:16, typically 1080 × 1920. Respect source cadence and requested delivery. Use the actual destination overlay to test the crop. As a first sketch, keep essential copy inside x = 8–84% and y = 12–77% of the visible picture. Adapt when the platform, language or footage needs a different safe region.
- Let the eye land on one thing at a time. Check the image in grayscale and at phone size. A supporting label should read after the subject. Delete shapes, flourishes and duplicate titles that compete with the current point.
- For a speaker, start near eye level with a stable eyeline and room in the direction of gaze. Capture the gesture and its result. Preserve small expressions, breath and reaction time. Keep words off the eyes, mouth, demonstrative hands and product. If the speaker moves into the caption, choose a new anchor at a phrase boundary and keep it steady.
- For an object, open on a distinctive detail, use a wide or three-quarter view for context, and match orientation and contact across cuts. Track reflections, edge light and texture. For diagrams keep line weights, stroke caps, corner radius, apparent perspective and lighting coherent. Let the chart baseline and numeric scale stay fixed.
- Select a restrained environment with foreground, subject and background separation. Shape the key light, use natural shadow falloff and control bright reflections. Preserve skin tones, material color and highlight detail. Match exposure and white balance between shots. Use a subtle localized scrim over busy footage only where contrast requires it.

### Captions and typography

- Establish roles before animation. A readable semibold sans (roughly 550–650 where the family supports it) carries speech. A real italic of that family or a compatible editorial serif can accent a meaningful noun, contrast or emotional turn. Check the actual rendered glyphs, x-height, baseline, ascenders, descenders and punctuation. Avoid simulated skew or bold. Choose a typeface with proper shaping for the script.
- Start with one or two families and one accent hue. A pale caption on dark footage can use warm ivory and champagne, a light scene deep ink and bronze. Contrast must work against the actual pixels throughout the hold. Aim for at least 4.5:1 for normal-size copy and 3:1 for large copy. Use shape or weight alongside color for critical distinctions. Retain neutral text on beats that need no emphasis.
- For dialogue at 1080 px width, try 54–76 px as a starting font size. Use a larger size for short display phrases. Size according to the actual image and script. Check italics for overhang. Center by visible ink or align to a chosen grid. Avoid single-word leftovers on a second line. Keep consistent line spacing, about 1.08–1.22 times the size for Latin scripts, expanding when marks need space.
- Break on spoken phrases, usually one or two lines. Keep punctuation and supporting words with their phrase. Write the full caption accurately before styling any words. Preserve complete captions for accessibility where speech is present. A short emphasis title cannot replace a full transcript.
- Plan a position for each role. Start short speech captions around 64–73% of picture height where clear. Place a graphic label near its object with enough separation. Reserve the final line width, wrap and baseline before revealing words. Check the first, busiest and last frames for collisions. Never let a newly emphasized word reflow earlier letters.
- For English speech, test at about 12–17 characters per second of stable display, counting spaces. Rephrase allowed display copy, retime or regroup if it cannot be read. Preserve spoken meaning and sync. Adapt to reading level, language and number complexity. A one-word accent may resolve faster if the phrase stays visible.

### Motion and timing

- Tie each entry to a spoken cue, gesture, value change or purposeful beat. Start with a subtle 12–26 px rise at 1920 px height plus opacity over 0.16–0.26 seconds. Decelerate into a still baseline. Stagger words by 0.06–0.14 seconds when useful. Give the key word extra time where meaning warrants it. Convert seconds to frames at the project rate and check actual timestamps on variable-rate media.
- Choose one repeatable entrance per role. Alternatives include a masked reveal aligned to an edge or a restrained scale from 98% to 100%. Allow the viewer to read the complete phrase fully settled. Cut directly at a cut or use a short 0.10–0.18 second exit. Avoid stacking bounce, zoom, glow, blur and rotation on ordinary words.
- Animate graphics in order of meaning. Establish a stable reference, reveal the change, then show the result. Anchor expansion to its origin, pin leader lines to the correct object and keep important numbers legible through intermediate states. Hold long enough to compare before and after. Check counter accuracy and unit labels.
- Distinguish camera motion from element motion. Use a deliberate camera move, close crop or focus shift when it reveals information. Match cuts by gaze, direction, shape or position. Use a clean cut as the default. A mask, wipe or dissolve should have a visible reason. Inspect first/last motion frames, joins, unexpected black frames and the last-to-first join on loops.
- For sound, check spoken-word timing, intelligibility, room tone, lip closures and contact cues. Use only authorized audio. Use intentional silence when appropriate. Avoid an effect on every caption.

## Delivery test

Play at normal speed with sound, then muted at phone size. Read the captions aloud while watching the action. Step the encoded file at source detail through captions and transitions. Verify the following.

1. Does the first frame show what matters? Can the viewer follow the idea without searching the frame?
2. Does the chosen emphasis make sense when the highlighted words are read together? Are each accent, italic and variation deliberate?
3. Does any entrance cause reflow, flash an incorrect word, cover a face, clip a glyph or jump between anchors? Does an overlaid interface obscure any essential text?
4. Can the viewer read the entire phrase and see the important action? Are transitions and facial reactions given enough time?
5. Are lighting, environment, perspective and graphical edges stable? Check the output for halos, banding, softness, aliasing, dropped frames, sync and delivery settings.
6. Record any mandatory failure as an issue. A wrong claim, unreadable required text, incorrect price, missing key action, or required caption hidden by controls blocks approval. For a minor issue, give the smallest repair. Use [the rubric](quality.txt) and mark unobserved factors unverified. Only show the agent-reviewed export after PASS with an unrounded overall score strictly above 9/10. For any other result, repair or complete the checks and reassess first.
