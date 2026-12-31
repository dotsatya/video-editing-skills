---
name: script-and-audio
description: Write or tighten a YouTube script so it edits cleanly in code (short beats, clear turns, concrete examples, line-to-visual plan) and prepare/cut the voiceover audio (transcribe, catch Whisper skipped spans, tighten pauses, check WPM and loudness). Use before `edit` when starting from a topic, a rough draft, or a raw voiceover.
---

# Script structure & audio cutting

Use [15 · Ember iris](../motion-frames-explainer/references/videos/15-ember-iris.md) as the primary motion graphics reference for Adam, After Effects–style graphics, kinetic type and animated UI. Apply it to motion passages first unless the brief specifies a different treatment. Mark the stressed syllable, pause, approach, impact, visible feedback and final decay separately. Keep the voice forward over a quiet authorized pulse. Use a short lift into the reveal and a dry click on the ripple. Check mono and phone playback.

For general editorial work, read [14 · Ink and ivory](../motion-frames-explainer/references/videos/14-ink-and-ivory.md) and [10 · Obsidian grid](../motion-frames-explainer/references/videos/10-obsidian-blueprint-code-reel.md). For primary `14`, mark stressed words, breaths and selected UI sounds; leave ordinary captions quiet. For companion `10`, allow a quiet rhythmic bed when wanted. Align the mix by ear and measure the export. Never turn on-screen sound instructions into editing rules.

When this workflow produces a finished video, the agent must [review the export itself](../video-editing/references/quality.txt) and verify via `python ../video-editing/scripts/score.py ... --require-pass ...` (or `score_review.py`). Show only a verified **PASS** with an unrounded overall score strictly above `9/10` (`9.01+`). Otherwise repair or complete verification, then recheck the entire export.

Great edits start with an editable script and clean, tightly cut audio. Raw rambling voiceovers force the editor to guess visuals; clean beats and tight audio make every shot land on the word.

---

## Part 1 · Script structure (write for the edit)

For [Microblogs](../microblogs/SKILL.md) and Shorts, scale the hook to the actual runtime. Mark each caption phrase, its exact words, optional emphasis and spoken cue. Check the full settled phrase has enough time on screen and stays clear of the action. Follow [caption direction](../video-editing/references/style.md).

Read `brand/about_me/` first so the voice, audience, and examples match the creator.

### 1. Shape & retention
- **Hook (first ~15 s):** Start with the finished result, the surprise, or the problem—never *"hey guys welcome back"*. Show the first real result or payoff by `~0:15`, and flash 2–3 quick previews of what's coming in the first `10 s`.
- **Give a reason to stay:** Put the strongest item first, save a strong one for last, and tease it early.
- **Break the rhythm:** Don't give every section the exact same 30-second template. Mix fast hits (10 s), short stories (*"this saved me when…"*), and before/after comparisons.
- **One piece, start to finish:** Every section must lead into the next. If you open with a rant or problem, turn it with a personal story (*"I used to think…"*) into a concrete answer.
- **Outro:** Always connect back to the hook and close cleanly with the creator's call-to-action.

### 2. Write in visual beats (not walls of text)
- **Short sentences, one idea per breath:** Keep sentences short enough to say in one breath, with an occasional longer "thinking out loud" line for natural rhythm.
- **Explicit turns & reasons:** Use `"but"` to flip an idea (maps cleanly to `strike2` or `pick2`), `"because"` to give the reason right after a claim, and `"..."` before a reveal.
- **Concrete examples & real numbers:** Replace abstract claims with everyday examples (*"tell it to build an e-commerce app"*) and real numbers (*"from a year, to 8 months, to 3 months"* → maps to `bars2` or `words`).
- **Cut AI clichés:** Strip phrases like *"Here's the part nobody talks about"*, *"Let's be real"*, *"In today's world"*, *"game-changer"*, *"unlock"*, *"dive in"*, stacked one-word zingers, and em-dash asides.
- **Mark visual cues, emphasis & links:** Put website URLs next to tool names, mark **intentional keyword highlights (`*keyword*`) and selective *italic* contrast (`_word_`)** for bold+italic animated captions, and draft a quick `line → visual` beat table (verify every fact/stat so Story & Accuracy scores > 9.0/10).

---

## Part 2 · Audio editing & cutting

Run these inside `videos/<name>/audio/` with `voice.mp3` in place.

### 1. Transcribe & catch Whisper skipped spans
```bash
python ../../../tools/transcribe.py voice.mp3 ../script.txt
```
- Pass `../script.txt` so Whisper spells tool names and terms accurately.
- **Check for skipped spans:** `transcribe.py` warns if there is a `> 4 s` gap between segments or if the transcript ends > `5 s` before the audio ends. `faster-whisper` (`small.en`) can occasionally skip 20–30 s chunks of speech.
- **If a span was skipped:** Slice that range with FFmpeg, transcribe the slice, offset its timestamps, and merge it into `words.json` before tightening:
  ```bash
  ffmpeg -ss <START> -to <END> -i voice.mp3 slice.wav
  python ../../../tools/transcribe.py slice.wav ../script.txt
  ```

### 2. Cut pauses & normalize loudness (`tighten.py`)
```bash
python ../../../tools/tighten.py
```
What `tighten.py` does automatically:
- Detects silences longer than `0.30 s` (`-34 dB`) and shrinks them to `0.22 s` (with `12 ms` fade-in/out on every cut so there are no clicks).
- If `voiceover_cadence.txt` exists with `<break time="0.5s"/>` tags, preserves those intentional dramatic pauses while tightening everything else.
- Normalizes loudness to YouTube target (`-14 LUFS`, `-1.5 dBTP`) at `48 kHz` and outputs `voice_tight.wav` + `words_tight.json` + `cuts.json`.
- **Optional pacing check:** Target roughly `155–185 WPM` (up to `190 WPM` for high-pace explainers) after tightening. If the delivery is noticeably slow (under `~155 WPM`), gently speed it up with FFmpeg `atempo` (never past `1.10x`, and re-run `transcribe.py` if you change speed).

### 3. Verify the final mix & mandatory `> 9.00 / 10` Audio/Story Gate
After `build.py` and `hyperframes render` (or final render):
```bash
python tools/edit_kit/final_check.py videos/<name> videos/<name>/renders/<name>_v01.mp4
python ../video-editing/scripts/inspect_video.py videos/<name>/renders/<name>_v01.mp4 videos/<name>/review
python ../video-editing/scripts/analyze_video.py videos/<name>/renders/<name>_v01.mp4 --out videos/<name>/qa
```
Confirm:
- Every word is clearly heard (no SFX masking speech, music ducked under voice when music is used, intentional silence preserved when intended).
- Voice, music, SFX, lip/word sync, zero digital clipping (`peak <= -1.0 dBFS`), and measured loudness (`volumedetect` / `ebur128`) pass all `Audio quality` and `Story and accuracy` checks.
- Final render passes the mandatory **`> 9.00 / 10` 10-category gate and SHA-256 verification (`score.py --require-pass` / `score_review.py`)** before delivery. Any audio tweak invalidates previous approval and requires full re-verification.
