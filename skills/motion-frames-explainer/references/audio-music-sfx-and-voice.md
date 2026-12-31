# Audio, Music, SFX & Real-Human Voice Blueprint

Read [14 · Ink and ivory](videos/14-ink-and-ivory.md) and [10 · Obsidian grid](videos/10-obsidian-blueprint-code-reel.md). The primary 14 sound is close narration with sparse action cues. The quieter grid variation 10 has a soft underlying beat. These profiles and explicit briefs take precedence over generic presets. Measure the final mix. A detected onset may be speech or percussion. Never treat the onset count as a quota for added sounds.

Empirically reverse-engineered from 24 reference videos (SaaS explainers, motion graphics, 3D flythroughs, and talking-head hybrids) using `librosa` spectral/onset/BPM measurements and frame-locked audio listening.

---

## 1. Real-Human Voiceover & Delivery (Never Robotic)

Whether recording live human speech or directing/processing AI TTS (`edge-tts`, `kokoro-onnx`, built-in voiceover, ElevenLabs), natural retention comes from **cadence, contrast, and tight breath control**:

- **Pacing & WPM:** `155–185 WPM` in fast explainers/reels (`5–11 words` per beat). Keep sentences short and spoken—not essay prose.
- **Dramatic Micro-Pauses (Rule of the Beat Gap):**
  - Insert `120–180 ms` clean pauses right before punchlines or numeric reveals (`"Zero dollars. [pause] That's what it costs..."`, `"You don't start tomorrow. [400ms clock-tick gap] You start now."`).
  - Between normal phrases, tighten gaps down to `80–120 ms` (`auto-editor` / `-32 dB` trim) while preserving subtle natural breath intakes so speech never sounds mechanically clipped.
- **Human Inflection & Conversational Markers:**
  - Vary pitch across beat roles: slight upward lift on hooks/questions, steady crisp cadence on steps (`Step 1..4`), warm relaxed drop on punchlines.
  - Natural conversational phrasing (`"Okay, like..."`, `"Wait—no way"`, brief warm chuckle or short pause before pivot) immediately breaks the stiff AI narrator illusion.
- **Voice Processing Chain (`FFmpeg` / Mastering):**
  - **High-pass filter:** `85 Hz` (`highpass=f=85`) to remove rumble/handling thumps.
  - **Proximity & Presence EQ:** Subtle warmth at `160–220 Hz` (`+1.5 dB` for close-mic intimacy), gentle mud dip at `350–450 Hz` (`-1.5 dB`), crisp vocal clarity boost at `2.4–3.5 kHz` (`+2 to +3 dB`).
  - **Dynamics:** `2.5:1` to `3.5:1` light compression + soft limiter ceiling at `-1.0 dB` (or `0.0 dB` peak for loud social reels), targeting **`-11 to -14 LUFS`** (talking-head) or **`-15 to -18 LUFS`** (motion explainers).

---

## 2. Music Bed Archetypes, BPM & Spectral Separation

For music-led projects match genre, level and frequency balance to the visual style. Leave intentional silence and voice-only passages intact.

| Archetype | Tempo (BPM) | Spectral Profile | When to Use & Ducking Rule |
| :--- | :--- | :--- | :--- |
| **1. Clean SaaS / Corporate Pop** | `103–136 BPM` | Balanced low-mid chords (`50–65%` `120–500 Hz`), light pluck/marimba groove, soft kick | Product UI demos, multi-step tutorials, minimal tech spots. Duck **`-14 to -18 dB`** under voice; swell `+4 dB` on `0.4–1.0s` visual transitions. |
| **2. Deep Cinematic / Tension Drone** | `95–117 BPM` | Heavy sub-bass drone (`50–85%` `<120 Hz`), dark low-pass pad, **cleared `500 Hz–4 kHz` pocket** | Authoritative monochrome essays, split-screen comparisons, dark growth curves. Punctuate climax reveals with single `45–60 Hz` sub-bass drops. |
| **3. High-Velocity Phonk / Bass-House** | `123–172 BPM` | Dominant `808` sub-bass (`75–82%` `<120 Hz`), punchy snare/clap, vocal chops | Pure music-driven 3D UI carousels, flash-cut showcases, beat-locked reels. Lock every cut, flash, and card tilt to exact kick/snare transients (`0 ms` lag). |
| **4. Warm Lo-Fi / Groove Underscore** | `100–136 BPM` | Soft Rhodes/electric keys, brushed groove, muted kick (`-16 to -20 dB` below voice) | Conversational talking-head + cutaway reels (`active ~99%`). Carve `-2.5 dB` dip at `1.2–3.0 kHz` so spoken voice stays crystal clear on phone speakers. |

- **Sidechain / Envelope Ducking Spec:** Attack `30 ms`, Release `250 ms`, reducing music stem to **`-28 to -32 LUFS`** whenever voice is active (`-12 to -15 LUFS`).

---

## 3. Optional frame-locked effects

Select sounds for visible actions that benefit from an audible cue. Leave routine typography quiet. Reduce or remove any effect that masks speech.

### A. UI, Cursor & Typography Micro-SFX
- **Cursor Click / Pill Select:** Short crisp `1.2–2.2 kHz` mechanical mouse click (`15–30 ms` tail).
- **Auto-Typing Bursts:** Staggered soft mechanical keystrokes (`6–12 clicks/sec`) pitched subtly differently (`±5%` pitch jitter) so typing feels human.
- **Toggle Switch / Button Morph:** Tactile low-mid *thock* (`180 Hz`) paired with soft *pop* on `Toggle squash`, followed by a gentle glassy *chime/ding* (`800–1600 Hz`) on `Checkmark draw`.
- **Odometer / Number Roll:** Soft rapid *tick-tick-tick* ratchet during counting (`₹11,603 → ₹18,000` or `$215.777 → $250.928`), resolving on a muted harmonic ping.
- **Pills, Badges & Emojis:** Tiny upward sine *bloop/pop* (`180 → 420 Hz`, `50–80 ms`) for floating chips, tags, and popping avatar reactions.

### B. Transition & Whip SFX
- **Airy Whoosh (`0.18–0.30s`):** Smooth band-passed white-noise sweep (`300 Hz → 2.5 kHz → 400 Hz`) on card fan-outs, wipes, and camera pan/zooms.
- **Film-Burn / Whip Flash (`0.15–0.25s`):** Bright transient *swish + subtle tape/sparkle* bridging talking-head cuts into motion graphics.
- **Paper Tear / Card Flip (`0.12–0.20s`):** Crisp high-mid *rip/rustle* on torn-paper masks, index cards, and sticky-note reveals.
- **Riser → Sub-Drop (`1.0–1.5s`):** Filtered noise + pitch riser leading smoothly into a `45–60 Hz` soft bass bloom at section hooks.

### C. Narrative & Metaphor SFX
- **Time / Urgency:** Clean mechanical *pocket-watch ticks* (`60–120 BPM`) exposed during `0.3–0.5s` voice gaps.
- **Money / Savings:** Subtle *coin clink* or *cash-register ching* tucked low behind the voice (`-10 dB`).
- **Rejection / Error / Trash:** Soft muted *buzz/thud*, *scissor snip*, *diagonal slash swish*, or *wire-bin metallic clatter* when dismissing old tools/clones.
- **Completion / Celebration:** Subtle *confetti pop* or warm two-note harmonic chime on final render/follow clicks.

---

## 4. Anti-Fatigue Mixing Rules (Real-Human Polish)

1. **Zero Harsh Clipping:** Soft-clip/limit SFX transients; keep `whooshes` and `pops` warm (`< 6 kHz` dominant, avoid piercing `8–12 kHz` hiss).
2. **Pitch & Velocity Micro-Variation:** Never trigger the exact same pop or keystroke sample identically in rapid succession—apply `±4–7%` pitch/gain micro-variation.
3. **Rule of 1–2 SFX per Beat:** Only accent the primary focal change on screen; let background UI drift silently underneath so the mix breathes.
4. **Always Verify After Render:** Run `ffmpeg -af volumedetect` (or `ebur128`) to confirm voice + music + SFX stay balanced within target `LUFS` with zero clipping.
