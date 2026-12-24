# Intonation and Prosody Guide

This guide describes the intended human performance and practical ways to approximate it with limited TTS. Contour labels are production shorthand, not a substitute for listening to a native speaker.

## Contour notation

- **Rising ↗:** pitch moves upward towards the end or on the focused element.
- **Falling ↘:** pitch moves downward towards the end.
- **Level →:** pitch is sustained or relatively even. Use sparingly.
- **Fall-rise ↘↗:** pitch falls, then rises. Often signals reservation, contrast, uncertainty, politeness, or continuation.
- **Rise-fall ↗↘:** pitch rises and then falls. Can signal strong emotion, emphasis, surprise, or insistence.
- **Mixed:** describe movement across the phrase, such as a small rise on a name followed by a fall on the main clause.

## English: useful neutral defaults

| Utterance type | Common neutral contour | Qualification |
|---|---|---|
| Yes/no question | Often rising ↗ | Can fall when confident, formal, rhetorical, or complete. |
| WH-question | Often falling ↘ | Can rise when surprised, asking for repetition, or leaving the question open. |
| Statement | Often falling ↘ | Can rise when uncertain or seeking confirmation. |
| Incomplete list | Level or rising on non-final items; fall on final item | Follow meaning. |
| Confirmation check | Often rise on the tag | A fall can sound more assertive. |
| Echo question | Often rise-fall or strong rise | Surprise or disbelief. |
| Polite request | Often gentle fall-rise or rise | Avoid an exaggerated mechanical rise. |
| Incomplete thought | Often level or slight rise | Must sound unfinished. |

## Russian: practical defaults

Russian is not English with different words. Use these as broad guidance and check naturalness with a fluent Russian speaker when precision matters.

- Neutral complete statements commonly end with a fall.
- Neutral information questions often have a prominent pitch movement on the focused word and a falling phrase ending.
- Yes/no questions may rise, but the rise can be concentrated on the focused word rather than applied mechanically to the final syllable.
- Contrastive focus can create a sharp pitch accent.
- Surprise, disbelief, insistence, politeness, and unfinished speech change the contour.
- Avoid flattening Russian dialogue into monotone.

## Example: "Mom, am I Kazakh?"

**Sincere child asking for information**
- Intent: genuinely wants to know.
- Ideal contour: gentle rise towards and on "Kazakh".
- Emotion: curious, slightly uncertain.
- Focus: "Kazakh".
- Basic TTS route: use a question mark; set the line's pitch slightly above the character's neutral baseline if that is available; keep speed natural and volume gentle. This encourages a question but does not guarantee a rise specifically on "Kazakh".
- Stronger workaround: generate "Mom, am I" and "Kazakh?" as separate phrase chunks, then join with a natural short pause. Listen for a seam. If the second chunk sounds detached, regenerate using a longer chunk such as "am I Kazakh?".
- Status: **text-shaped** with one TTS line; **segmented** if the chunks are separately generated. Neither guarantees a precise within-word contour.

**Disbelief**
- Intent: checking something surprising.
- Ideal contour: stronger rise or rise-fall on "Kazakh".
- TTS route: slightly higher line pitch and more animated punctuation may help. Use phrase segmentation only if the result materially improves after listening.

**Challenge**
- Intent: pushing back.
- Ideal contour: firm fall or rise-fall.
- TTS route: lower or firmer line pitch if available, deliberate speed, and a full stop or question mark according to syntax. Do not rely on punctuation alone.

## Practical TTS control ladder

Use the least complex option that works:

1. **Line-level controls:** speed, pitch, volume. Record exact settings or relative values against the character's normal preset.
2. **Punctuation and wording:** use ordinary commas, full stops, question marks, ellipses, and sentence splitting. Use sparingly. Rewriting for natural focus is often better than adding punctuation.
3. **Phrase segmentation:** split at a natural syntactic or breath boundary, not automatically before the target word. Give chunks IDs such as L014-A and L014-B. Generate separately and assemble in order.
4. **Post-production:** if the editor offers pitch adjustment on a selected region, use a subtle change on the target phrase. A volume envelope changes loudness, not pitch. Check for metallic or unnatural sound.
5. **Human recording:** reserve for a line where exact emotional or word-level intonation is essential and the automated result is not convincing.

## Segmentation rules

- Do not split every sentence. Reserve this for story-critical lines.
- Prefer meaningful chunks, normally a short phrase rather than one isolated word.
- Preserve the original complete line in the script and retain the same dialogue ID.
- Add segment IDs, exact segment text, order, intended setting, and assembly note.
- Avoid cutting through a word or consonant-vowel transition.
- Use a small natural pause or a subtle crossfade only when it sounds right.
- Compare the assembled line with a single-pass version. Keep the more natural take.
- If the seam is audible, use a longer segment or revert to one pass.

## Stress and focus

- Mark one primary focus word per short line unless meaning requires more.
- Stress is not shouting.
- Use contrastive stress only when there is a real contrast.
- For Russian, mark lexical stress only when pronunciation guidance is needed or the word is ambiguous. Do not confuse lexical stress with sentence focus.

## Punctuation is not pitch automation

Punctuation can influence phrasing and pauses. It cannot reliably place a pitch rise on one selected word. Never promise that a comma, capital letters, ellipses, or an exclamation mark will create a precise contour.
