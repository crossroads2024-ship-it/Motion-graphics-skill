# JO Script Director: Quality Checklist

A script is not production-ready until every applicable item passes.

## Dialogue and story
- [ ] Every line has a speaker and unique ID.
- [ ] Dialogue sounds natural when read aloud in its stated language.
- [ ] Character intention is clear from the scene.
- [ ] Russian and English code-switching is intentional and natural.
- [ ] Character voice and continuity are consistent.
- [ ] Dialogue is age-appropriate and culturally respectful.

## Voice direction: mandatory for every spoken line
- [ ] Speech act is identified.
- [ ] Communicative intent is identified.
- [ ] Intonation contour is specified, including where the pitch movement occurs.
- [ ] Emotion is specified and matches the scene.
- [ ] Main stress/focus is identified where useful.
- [ ] Pace is specified.
- [ ] Pause is specified, or explicitly marked "none".
- [ ] Voice quality is specified when it materially affects delivery.
- [ ] Pronunciation notes are included for potentially misread names or words.

## Animation
- [ ] Facial expression supports the line.
- [ ] Eye direction and gesture are included when relevant.
- [ ] Mouth movement can be synchronised to the spoken line.
- [ ] Cues do not contradict the character's action or emotional state.

## TTS and handoff
- [ ] Spoken text is separate from all production directions.
- [ ] Clean dialogue-only export is included.
- [ ] Provider-specific controls are used only when confirmed to exist.
- [ ] Unsupported directions are retained as human voice-direction notes, not falsely represented as machine controls.
- [ ] Ambiguities are flagged rather than silently guessed.

## Release gate

**PASS:** Every spoken line has complete direction, the dialogue-only export is clean, and no material ambiguity remains.

**HOLD:** Any line is missing direction, the speech act or intention is unclear, or the selected TTS engine cannot implement a critical requirement without an alternative plan.

A checklist pass confirms script completeness. It does not prove that the generated voice has performed the contour correctly. Listen to the rendered audio and compare it with the direction before approving the take.
