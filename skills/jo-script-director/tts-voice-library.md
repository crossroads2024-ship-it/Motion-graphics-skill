# JO Russian TTS Voice Library

## Purpose and status

This document defines the approved local-first Russian TTS pilot library and the rules for adding further voices. It exists to prevent JO production from depending on temporary free web services, rate-limited APIs or models that disappear.

**Current verified position:** three Russian Piper medium voices are listed by the Piper project's own commercial-use guidance as having training chains whose dataset licences permit commercial use: Denis (CC0), Dmitri (CC0) and Natasha (CC BY 4.0). This is a starter library, not a complete six-to-eight-character cast. Do not claim that six to eight fully cleared Russian voices have been found.

The Piper project warns that code, weights and voice-data rights are separate. Its runtime is GPL-3.0-or-later. Each model's own MODEL_CARD must be retained and the full training chain checked. Whether a trained model is a derivative of its training recordings remains legally unsettled. For commercial use, obtain legal advice where necessary.

## Approved candidates for the JO pilot

| Model ID | Voice | Dataset terms in current Piper guidance | Permitted use status | Notes |
|---|---|---|---|---|
| ru_RU-denis-medium | Denis | CC0; trained from rdh, whose source recordings are CC0 | Listed by Piper as commercially usable | First male candidate |
| ru_RU-dmitri-medium | Dmitri | CC0; trained from hifi_tts_92, whose dataset is CC BY 4.0 | Listed by Piper as commercially usable | Male candidate; retain attribution for the base dataset |
| ru_RU-natasha-medium | Natasha | CC BY 4.0; trained from hifi_tts_92, whose dataset is CC BY 4.0 | Listed by Piper as commercially usable | Female candidate; attribution required |

Use the current official Piper commercial-use page as the authoritative candidate list and re-check it before downloading. The exact downloaded model card must match the current approved training chain. In particular, a stale model file with the same filename may have an older, more restrictive training chain.

Official references:
- Piper runtime: https://github.com/OHF-Voice/piper1-gpl
- Piper voice licensing: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md
- Piper commercial-use list: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md
- Official Russian Piper model directory: https://huggingface.co/rhasspy/piper-voices/tree/main/ru/ru_RU
- Denis model card: https://huggingface.co/rhasspy/piper-voices/blob/main/ru/ru_RU/denis/medium/MODEL_CARD
- Dmitri model card: https://huggingface.co/rhasspy/piper-voices/blob/main/ru/ru_RU/dmitri/medium/MODEL_CARD
- Natasha model card: https://huggingface.co/rhasspy/piper-voices/blob/main/ru/ru_RU/natasha/medium/MODEL_CARD

## Models not approved for monetised JO output

- Ruslan: its model card identifies CC BY-NC-SA 4.0 dataset terms. Do not use for monetised JO production without a separate written permission that covers the intended use.
- Silero Russian models: the Silero model repository states that its models are under CC-NC-BY, except for the base CIS TTS models under MIT. Do not treat the ordinary Russian multi-speaker models as commercially cleared. Do not assume the MIT exception applies to the Russian voice set.
- RHVoice Lab voices: the RHVoice project states that RHVoice Lab voices are CC BY-NC-ND 4.0 unless specific integration permission is obtained. Do not use these voices for monetised JO output without written permission.
- Community Piper voices: do not approve a model merely because a model directory says MIT or Apache. Verify the speaker's consent, dataset provenance, model card, training chain and redistribution terms. If provenance or speaker rights are absent, mark RESEARCH ONLY.

## Character allocation

Do not assign a permanent character identity based on a model's name or gender label alone. Audition the three candidates using the same Russian test pack and evaluate the actual sound.

The initial cast needs six recurring voices: father, mother, boy, girl, grandmother and grandfather, plus one or two occasional male characters. The three verified models are not enough to provide six to eight genuinely distinct cleared identities.

For the pilot, Claude may audition the three approved voices and propose temporary allocations. It may suggest reusing a model for more than one character only if the voices remain distinguishable in a full scene and the user approves. Small changes in speed or pitch may be tested, but do not claim that they create a genuinely different actor. Do not make permanent assignments without user approval.

The preferred long-term solution is to identify at least three more female/male Russian voices with documented commercial rights, or record original performances from consenting voice actors and obtain written commercial releases. Do not clone a real person's voice without explicit informed permission covering synthetic voice generation and publication.

## Local-first implementation requirements

1. Use Piper locally/offline after models are downloaded. Do not call a hosted free TTS website or API for every line.
2. Pin the exact Piper runtime version and model revision. Do not silently update weights.
3. Store model files outside Git unless the user explicitly approves committing large binary files. Do not add 60 MB model weights to the repository by default.
4. Keep a local model manifest containing model ID, source URL, revision/commit, SHA-256, file size, model-card copy, dataset licence, base model, commercial status, attribution and date checked.
5. Retain each MODEL_CARD beside the downloaded model. If a model is redistributed, retain its licence and attribution notices.
6. Generate each line to a local WAV file using a stable dialogue ID and character ID. Never rely on a temporary browser session or remote quota.
7. Cache successful outputs. Re-synthesise only when the approved spoken text, voice, pronunciation or direction changes.
8. Log engine errors, model-not-found errors, invalid text, timeout and audio validation failures separately. A failed generation must not silently substitute a different character voice.
9. Provide a deterministic fallback: retry once locally, then report the exact failure and keep the previous approved take. Never fall back to an unapproved online voice.
10. Use an audition script with neutral, question, playful, irritated, affectionate, surprised and quiet emotional lines. Listen to the generated WAV files before approving a voice.
11. Do not download all candidate models automatically. Check disk space and obtain user approval before downloading large weights.
12. Do not upload generated dialogue, family recordings or voice models to external services without user approval.

## Required integration into JO Script Director

- Read this document whenever the user asks about TTS, voice casting, voice generation, voice libraries or audio production.
- Keep canonical dialogue unchanged. TTS-specific pronunciation text must be stored separately from the approved script.
- Add stable character IDs and voice IDs to the production script. Do not infer a voice from a speaker name.
- Produce a voice manifest and an audition report before any final voice assignment.
- Record the exact model and runtime version used for each rendered line.
- Keep script status, voice status, audio status and licence status separate.
- Do not report VOICE: APPROVED or LICENCES: CLEARED until the user has heard the audition and the licence evidence is recorded.
- Do not activate paid services, upload private material, publish or overwrite approved audio without explicit user approval.

## Acceptance gate

A voice is eligible for production only when all are true:
- Russian pronunciation is intelligible and suitable for the character.
- It has been auditioned across several emotional and conversational contexts.
- The exact model card and complete training chain are retained.
- The code, model and dataset terms have been checked separately.
- Commercial use is permitted for the intended JO use, with required attribution recorded.
- The user has approved the audition.
