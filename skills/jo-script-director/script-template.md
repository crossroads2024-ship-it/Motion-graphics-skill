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
- **Voice/TTS engine:** specify if known; otherwise "not selected"
- **Character voice baseline:** normal speed, pitch, and volume preset, if known
- **Audio editor:** specify if known; otherwise "not selected"

## Scene [number]: [short title]

**Visual context:** Describe what the audience sees in one or two sentences.

**Character objective:** What each speaker wants in this moment.

### Dialogue line

**ID:** S01-L001  
**Speaker:** [Character]  
**Language:** [Russian / English]  
**Spoken text:** "Exact complete words spoken."  
**Speech act:** [Question / statement / request / command / exclamation / fragment / other]  
**Intent:** [What the character means to achieve]  
**Ideal intonation:** [Contour + exact focus location + why]  
**Emotion:** [Primary emotion + nuance]  
**Stress/focus:** [Word or syllable; explain only if useful]  
**Pace:** [Slow / measured / natural / brisk / fast]  
**Pause:** [Exact location and purpose, or none]  
**Voice quality:** [Warm / breathy / firm / hesitant / excited / etc., or neutral]  
**Animation cues:** [Face, eyes, head, gesture, posture, mouth movement]

**TTS settings:**  
- Speed: [value or baseline-relative direction]
- Pitch: [value or baseline-relative direction]
- Volume: [value or baseline-relative direction]
- Punctuation/text shaping: [exact text treatment, if useful]
- Implementation status: [direct / text-shaped / segmented / post-produced / approximate]
- Limitation: [what the engine cannot target precisely]

**Segment plan (only when needed):**

| Segment ID | Exact text | Order | Settings / purpose |
|---|---|---:|---|
| S01-L001-A | [Phrase chunk] | 1 | [Settings] |
| S01-L001-B | [Phrase chunk] | 2 | [Settings] |

**Assembly note:** [Pause, order, room tone, crossfade, or "not needed"]

## Clean dialogue-only export

Provide the complete original spoken line in recording order. Keep dialogue IDs and speaker labels as metadata, but do not include emotion labels, arrows, stage directions, or TTS notes in the actual text.

## TTS settings sheet

| Dialogue ID | Character | Speed | Pitch | Volume | Implementation status |
|---|---|---|---|---|---|

Use the user's actual available scale. Do not invent numeric values or assume a provider's parameter range.

## Production notes

- **Ambiguous lines requiring approval:**
- **Names and pronunciation:**
- **Continuity checks:**
- **Known TTS limitations:**
- **Lines requiring manual editing or human recording:**
- **Voice generation status:** Not generated / draft / approved
