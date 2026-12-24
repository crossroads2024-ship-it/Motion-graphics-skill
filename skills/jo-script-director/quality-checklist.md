# JO Script Director: Quality Checklist

A script is not production-ready until every applicable item passes. Report script quality and audio-realisation quality separately.

## Dialogue and story
- [ ] Every line has a speaker and unique ID.
- [ ] Dialogue sounds natural when read aloud in its stated language.
- [ ] Character intention is clear from the scene.
- [ ] Russian and English code-switching is intentional and natural.
- [ ] Character voice and continuity are consistent.
- [ ] Dialogue is age-appropriate and culturally respectful.

## Voice direction
- [ ] Speech act and communicative intent are identified.
- [ ] Ideal intonation contour is specified, including where the movement occurs.
- [ ] Emotion matches the scene.
- [ ] Main stress/focus is identified where useful.
- [ ] Pace and pauses are specified.
- [ ] Pronunciation notes are included for potentially misread names or words.

## TTS feasibility
- [ ] Desired performance is distinguished from controls the engine actually supports.
- [ ] Per-line speed, pitch, and volume are supplied when those controls exist.
- [ ] Numeric values use the user's actual settings scale; no invented ranges.
- [ ] Punctuation is treated as an influence on phrasing, not precise pitch control.
- [ ] SSML or provider-specific controls are used only when verified.
- [ ] Critical word-level contours have a practical fallback: phrase segmentation, post-production, human recording, or explicit approximation.
- [ ] Segmentation is used selectively and at natural phrase boundaries.
- [ ] Segment IDs, exact text, order, and assembly instructions are supplied when needed.
- [ ] No unsupported capability is promised.

## Animation
- [ ] Facial expression supports the line.
- [ ] Eye direction and gesture are included when relevant.
- [ ] Mouth movement can be synchronised to the spoken line.
- [ ] Cues do not contradict the character's action or emotional state.

## Audio review
- [ ] Rendered audio has been listened to, not merely assumed correct from the script.
- [ ] Pitch and speed changes sound natural and remain consistent with the character.
- [ ] Segmented clips have no distracting gaps, clicks, abrupt changes, or unnatural joins.
- [ ] The assembled line has been compared with a single-pass alternative where segmentation was used.
- [ ] Critical contour is marked **achieved**, **approximate**, or **not achieved**.

## Release gate

**SCRIPT PASS:** Dialogue is natural, fully directed, and cleanly separated from production notes.

**AUDIO PASS:** The rendered voice has been reviewed and the intended performance is convincing enough for the scene.

**HOLD:** A story-critical delivery remains unclear, a required control is unavailable with no fallback, or audio has not been reviewed.

A complete script is not proof of a correct performance. Never mark an intonation target as achieved without listening to the rendered audio.
