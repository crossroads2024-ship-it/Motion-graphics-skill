# Low-Cost TTS Intonation Workarounds

This playbook is for voice engines with only per-line speed, pitch, and volume controls, plus basic punctuation.

## The target

Do not ask a basic engine to do word-level pitch automation. Instead, choose a practical route that preserves natural speech.

## Route A: One-pass generation

Use when the line is ordinary or the contour is not story-critical.

1. Keep the full natural sentence.
2. Set line-level speed, pitch, and volume relative to the character's baseline.
3. Use conventional punctuation.
4. Generate and listen.
5. Mark the result approximate if the exact contour is not audible.

## Route B: Rewrite for natural focus

Use when the meaning permits a more speakable construction.

- Put the key information in a natural focus position.
- Break a long sentence into two short clauses if the character would naturally pause.
- Prefer a natural question or tag over decorative punctuation.
- Never add capitals, repeated punctuation, or spelling distortions as fake pitch controls.

Example:
- Original: "Mom, am I Kazakh?"
- Alternative where context supports it: "Mom... I'm Kazakh?"
- These are not interchangeable in meaning. Use the alternative only if the child is echoing or checking something already suggested.

## Route C: Phrase segmentation

Use when a particular phrase needs a noticeably different pitch, pace, or energy.

1. Keep the full line as the master dialogue record.
2. Identify a natural boundary.
3. Split into short phrase chunks, not automatically one word per file.
4. Generate each chunk with its own line-level settings.
5. Assemble in the correct order.
6. Add a natural pause or subtle crossfade only if needed.
7. Listen for changes in room tone, vocal texture, loudness, and rhythm.
8. Compare against a one-pass render. Keep the more natural result.

Example plan:

Master line: "Mom, am I Kazakh?"

- Chunk A: "Mom, am I"
- Chunk B: "Kazakh?"

The second chunk can be generated with a slightly higher pitch setting. This may create a stronger perceived rise, but it does not guarantee a natural pitch glide within the word. If the join sounds detached, generate "am I Kazakh?" as one chunk instead.

## Route D: Audio post-production

If the editor supports pitch adjustment on a selected region or pitch automation, adjust the target phrase subtly after generation. Preview before committing.

Important distinctions:
- Volume automation changes loudness, not pitch.
- Speed changes duration and may change perceived energy, but is not a reliable substitute for intonation.
- Pitch shifting an isolated word can sound disconnected from the rest of the sentence.
- Large pitch shifts can make a child voice sound artificial.

## Route E: Human performance

Use a human recording only when the line is emotionally central and the automated result repeatedly fails. A short manual recording can be reserved for a handful of key lines rather than the whole episode.

## Local finishing utility

The repository includes an optional offline desktop utility at `tools/jo-voice-finisher/`.

Use it when the user has generated audio files and wants to:
- trim one source recording into phrase-sized sections by adding the same file more than once;
- arrange the sections in order;
- set separate speed, pitch, volume, and pause values per section;
- preview and export the assembled dialogue.

It requires Python 3 and FFmpeg. FFplay is optional for in-app preview. The tool does not generate voices, infer word boundaries, display a waveform, or perform automatic word-level pitch automation. It is not a substitute for listening to the final joined line.

## Production decision

For each line, choose one:
- **DIRECT:** available engine controls are sufficient.
- **TEXT-SHAPED:** wording and punctuation encourage the intended phrasing.
- **SEGMENTED:** phrase chunks use separate settings and are assembled.
- **POST-PRODUCED:** the generated audio receives a targeted edit.
- **APPROXIMATE:** the engine cannot reliably realise the requested detail.
- **HUMAN:** recorded performance is required.

Never label an approximate take as exact.
