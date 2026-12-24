# JO Script Director: Production Script Template

Use this format for every episode. Duplicate the dialogue block for every spoken line.

## Episode header

- **Series:**
- **Episode / scene:**
- **Scene location and time:**
- **Characters present:**
- **Scene objective:**
- **Emotional progression:**
- **Primary language:** Russian / English / mixed
- **Target voice or TTS engine:** specify if known; otherwise "not selected"

## Scene [number]: [short title]

**Visual context:** Describe what the audience sees in one or two sentences.

**Character objective:** What each speaker wants in this moment.

### Dialogue line

**ID:** S01-L001  
**Speaker:** [Character]  
**Language:** [Russian / English]  
**Spoken text:** "Exact words spoken by the character."  
**Speech act:** [Question / statement / request / command / exclamation / fragment / other]  
**Intent:** [What the character means to achieve]  
**Intonation:** [Contour + where the pitch changes + why]  
**Emotion:** [Primary emotion + nuance]  
**Stress/focus:** [Word or syllable; explain only if useful]  
**Pace:** [Slow / measured / natural / brisk / fast]  
**Pause:** [Exact location and duration/purpose, or none]  
**Voice quality:** [Warm / breathy / firm / hesitant / excited / etc., or neutral]  
**Pronunciation:** [Only if needed]  
**Animation cues:** [Face, eyes, head, gesture, posture, mouth movement]  
**TTS implementation:** [Provider-specific supported controls, or "manual direction; engine not specified"]

Repeat this block for every line, including short interjections such as "Oh", "Hmm", laughter, and audible non-verbal vocalisations. Label non-verbal sounds separately from spoken dialogue.

## Clean dialogue-only export

Provide a separate block with only the exact spoken words, in recording order. Keep dialogue IDs and speaker labels as metadata, but do not include emotion labels, arrows, stage directions, or notes in the actual TTS text.

## Production notes

- **Ambiguous lines requiring approval:**
- **Names and pronunciation:**
- **Continuity checks:**
- **TTS limitations:**
- **Voice generation status:** Not generated / draft / approved
