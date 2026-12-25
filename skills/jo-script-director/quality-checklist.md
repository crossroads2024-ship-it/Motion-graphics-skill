# JO Script Director: Quality Checklist

A script is not production-ready until every applicable item passes. Report script quality and audio-realisation quality separately. Natural, idiomatic dialogue is a release requirement, not an optional stylistic preference.

## Story and scene
- [ ] The scene has a clear trigger, development, and payoff.
- [ ] Each character has a believable objective.
- [ ] Characters react to one another rather than delivering disconnected speeches.
- [ ] The audience can understand the situation without characters explaining every detail.
- [ ] Humour and emotion arise naturally from the situation and relationships.
- [ ] The scene does not force an unnecessary moral or language lesson.

## Russian dialogue naturalness
- [ ] Russian-led dialogue was composed directly in Russian, not translated word for word from English.
- [ ] Every line sounds plausible when spoken aloud in its specific context.
- [ ] Word order, vocabulary, particles, pronouns, forms of address, and register are idiomatic.
- [ ] The dialogue sounds conversational rather than like written prose, an essay, a textbook, or generic AI output.
- [ ] Replies connect naturally to the preceding line.
- [ ] Sentence lengths and structures vary naturally.
- [ ] Short reactions, interruptions, incomplete sentences, and pauses are used where appropriate, not mechanically.
- [ ] Characters do not all share the same vocabulary, rhythm, and level of formality.
- [ ] Children's dialogue sounds age-appropriate and not like an adult explaining a lesson.
- [ ] Slang and colloquialisms are natural, restrained, and character-appropriate.
- [ ] Literal translations, redundant explanations, and unnatural TTS-oriented punctuation have been removed.
- [ ] The complete dialogue has been read aloud as a scene, not merely checked line by line.
- [ ] Uncertain idioms, jokes, and cultural references are flagged for native-speaker review.
- [ ] No claim of corpus or native-speaker verification is made unless that review actually happened.

## Character and cultural credibility
- [ ] Character voice and continuity are consistent with supplied references.
- [ ] Relationships and forms of address are believable.
- [ ] Cultural references are accurate and respectful.
- [ ] Code-switching between Russian and English is motivated by character or situation.

## Voice direction
- [ ] Every line has a speaker and unique ID.
- [ ] Speech act and communicative intent are identified.
- [ ] Ideal intonation contour is specified, including focus location.
- [ ] Emotion matches the scene.
- [ ] Main stress/focus is identified where useful.
- [ ] Pace and pauses are specified.
- [ ] Pronunciation notes are included for potentially misread names or words.
- [ ] Spoken text is cleanly separated from production directions.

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
- [ ] Listener reactions are considered, not only the speaking character.
- [ ] Mouth movement can be synchronised to the spoken line.
- [ ] Cues do not contradict the character's action or emotional state.

## Audio review
- [ ] Rendered audio has been listened to, not merely assumed correct from the script.
- [ ] Pitch and speed changes sound natural and remain consistent with the character.
- [ ] Segmented clips have no distracting gaps, clicks, abrupt changes, or unnatural joins.
- [ ] The assembled line has been compared with a single-pass alternative where segmentation was used.
- [ ] Critical contour is marked **achieved**, **approximate**, or **not achieved**.

## Release gate

**SCRIPT PASS:** Story, character voice, idiomatic Russian, performability, and production directions pass.

**SCRIPT REVISE:** Any important line sounds translated, stiff, generic, over-explained, or unlike the character. Revise before voice generation.

**AUDIO PASS:** The rendered voice has been reviewed and the intended performance is convincing enough for the scene.

**HOLD:** A story-critical delivery remains unclear, a required control is unavailable with no fallback, or audio has not been reviewed.

A complete script is not proof of natural dialogue. Grammatically correct Russian is not necessarily idiomatic spoken Russian. A complete direction block is not proof of a correct voice performance.


## Idiom and pragmatic expression audit

- [ ] Every idiom, set phrase, colloquial formula, nickname, teasing expression, and elliptical reply has been checked in its complete spoken form.
- [ ] No clipped idiom has been accepted merely because its intended meaning is recognisable.
- [ ] The expression's grammar, normal word order, required words, and shortened forms have been checked.
- [ ] Register and pragmatic effect suit the speaker, age, relationship, and moment.
- [ ] The expression has been tested in the full exchange, not only in isolation.
- [ ] Uncertain expressions are marked for native-speaker review and are not described as verified.
- [ ] The script distinguishes internal linguistic assessment from actual native-speaker review.

**Release rule:** Any important idiom or colloquial expression that remains questionable must be revised to a safer natural alternative or held for native review before TTS generation.
