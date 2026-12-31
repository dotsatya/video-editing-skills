# Type and motion study

This nine-second silent example demonstrates the creator’s request for a clean, refined treatment with a moderately bold base, intentional italics, an accent and animated words. It is an original design. All timings, colors and typefaces below refer only to this example. The linked YouTube sources have not been visually reviewed.

![Three scenes from the original animation](scenes.png)

## Scene map

The file contains 270 frames at 30 fps in a 1080 × 1920 picture. Frame numbers begin at zero. The two detected cuts agree with the animation timeline. There are no people, facial expressions, dialogue or music to review.

| Range | Framing, action and light | Caption and transition |
| --- | --- | --- |
| 0.00–2.80 s · frames 0–83 | A front-facing macro crop drifts left while the engraved green dial expands slightly. A thin hand advances in eight small steps per second. Warm highlights define the rim. A dark gradient protects the lower caption. | “One *second.*” holds from frame 17. Cut to the same circular form drawn on a light field. |
| 2.80–5.60 s · frames 84–167 | A locked diagram centers at 50% width and 41% height. Eight positions surround a number. A bronze line connects the dots as the count advances. Eight appears at frame 120, giving the viewer 1.6 seconds to see the answer. | “Eight *tiny* steps.” holds from frame 101. The emphasis turns bronze for contrast on ivory. Cut back to the round dial. |
| 5.60–9.00 s · frames 168–269 | The entire dial is now visible, centered at 50% width and 40% height. The radius slowly falls from 472 to 443 px while the hands continue. A thin divider and small spaced heading remain above the object. | “A *smoother* sweep.” holds from frame 187 to the clean end. No extra title competes with the result. |

## Caption construction

![Native-resolution caption crops from three encoded frames](captions.png)

The body is Open Sans Semibold. The accent is P052 Italic. The italic face needs a larger nominal size to give the phrase a balanced apparent height. The accents are champagne #E8C384 on dark green and bronze #86521E on the light panel. The base colors are #FBF6E9 and #0B2A26. These values come from the original design code. Compression can shift sampled colors.

| Caption | Body / accent size | Word animation start frames | Fully settled | Measured left–right | Measured top–bottom |
| --- | --- | --- | --- | --- | --- |
| One second. | 92 / 119 px | 3, 10 | 17 | 23.6–73.1% | 68.8–73.4% |
| Eight tiny steps. | 86 / 112 px | 84, 90, 94 | 101 | 18.1–79.4% | 69.2–74.9% |
| A smoother sweep. | 78 / 104 px | 170, 174, 180 | 187 | 14.8–81.9% | 69.4–74.3% |

Each word starts transparent 24 px below its final baseline. Over seven frame intervals, about 233 ms, it rises while opacity increases with a cubic ease-out. The first visible frame follows the transparent keyframe. The layout reserves the entire phrase before the first word appears. The baseline stays at y = 1408 px, 73.3% of picture height. Text leaves with the scene cut, with no competing exit effect.

## Verification and limits

- Measured differences and caption regions across all 270 decoded frames. The table uses approximate visible bounds at frames 30, 120 and 230, measured with brightness masks inside the caption band. The bounds describe the entire phrase.
- Reviewed a reduced-size overview of all 270 frames, additional sampled views, and original-size caption crops. The OCR missed “tiny” even though its italic letters are clear in the image. Verify words against the image and script.
- The opening camera position was adjusted to keep the dial label visible. The hand angles were separated for the opening and closing shots. The number 8 represents a movement with 28,800 beats per hour, or eight per second.
- This demonstrates the method and styling. It does not establish a match score to the 17 sources. A complete full-resolution playback and an actual Shorts interface check remain unverified.
