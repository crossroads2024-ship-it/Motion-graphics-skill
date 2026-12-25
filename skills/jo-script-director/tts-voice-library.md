# JO Russian TTS Voice Library

## Purpose and status

This document defines the local-first Russian TTS pilot library and the rules for adding voices. It prevents JO production from depending on temporary free web services, rate-limited APIs or models that disappear.

**Current documented commercial-use shortlist: seven voice profiles across three model families.** These are licence-screened candidates, not auditioned or approved character cast members. The three Piper voices remain listed by Piper's own commercial-use guidance. Two additional model families have been added after checking their model and dataset licence information: TeraTTSv2 and tiny-voca-ru. No model weights have been downloaded and no audio has been auditioned.

A licence-screened candidate is not automatically a production-approved voice. Retain the exact model revision, model card, licence files, dataset provenance and attribution requirements. The licence of the runtime, model weights, voice data and training dataset must be checked separately. Obtain legal advice if the intended use or derivative-work position is uncertain.

## Licence-screened candidates for JO auditions

| Model family | Voice ID | Voice profile | Model / voice-data terms | Commercial-use conditions | Local-use notes |
|---|---|---|---|---|---|
| Piper | ru_RU-denis-medium | Denis, male | CC0 training dataset in current Piper guidance | Piper lists it as commercially usable | Local/offline after download |
| Piper | ru_RU-dmitri-medium | Dmitri, male | CC0 model dataset context; hifi_tts_92 base dataset CC BY 4.0 | Piper lists it as commercially usable; retain attribution for the base dataset | Local/offline after download |
| Piper | ru_RU-natasha-medium | Natasha, female | CC BY 4.0 dataset | Piper lists it as commercially usable; attribution required | Local/offline after download |
| TeraTTSv2 | ru_f1 | Russian female voice prompt | TeraTTSv2 OpenRAIL-M with additional commercial attribution condition; training dataset is OpenRAIL | Commercial use permitted subject to the complete OpenRAIL-M use restrictions and public product attribution to TeraTTSv2 by TeraSpace, with a link where supported | ONNX Runtime; local CPU inference documented; no model fee or royalty stated |
| TeraTTSv2 | ru_m5 | Russian male voice prompt | Same as above | Same as above | Same as above |
| tiny-voca-ru | F | Female synthetic voice | Model code and weights Apache-2.0; training dataset CC BY 4.0; dataset card identifies synthetic Qwen3-TTS-generated speech and source provenance | Commercial use permitted under the stated Apache-2.0 and CC BY 4.0 terms; preserve attribution and notices | ONNX model approximately 21.4 MB; local CPU inference |
| tiny-voca-ru | M | Male synthetic voice | Same as above | Same as above | Same as above |

### Piper references

Use the current official Piper commercial-use page as the authoritative candidate list and re-check it before downloading. The exact downloaded model card must match the current approved training chain. A stale model file with the same filename may have an older, more restrictive training chain.

- Piper runtime: https://github.com/OHF-Voice/piper1-gpl
- Piper voice licensing: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md
- Piper commercial-use list: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md
- Official Russian Piper model directory: https://huggingface.co/rhasspy/piper-voices/tree/main/ru/ru_RU
- Denis model card: https://huggingface.co/rhasspy/piper-voices/blob/main/ru/ru_RU/denis/medium/MODEL_CARD
- Dmitri model card: https://huggingface.co/rhasspy/piper-voices/blob/main/ru/ru_RU/dmitri/medium/MODEL_CARD
- Natasha model card: https://huggingface.co/rhasspy/piper-voices/blob/main/ru/ru_RU/natasha/medium/MODEL_CARD

### TeraTTSv2 references and conditions

- Model card and model licence: https://huggingface.co/TeraSpace/TeraTTSv2
- Dataset: https://huggingface.co/datasets/langswap/dialogs-ru-emotional-conversations
- Commercial use is expressly permitted by the model author with no model licensing fees or royalties. The public product description must credit “TeraTTSv2 by TeraSpace” and link to the model where supported.
- The complete TeraTTSv2 Model License and upstream BigScience OpenRAIL-M terms apply, including use-based restrictions. Do not reduce this to a generic permissive licence.
- Recommended Russian prompts are ru_f1 and ru_m5. Other bundled styles may be tested, but do not assume that every style is equally natural in Russian.
- The model card identifies separate RUAccent components and notices. Preserve their separate licence notices.
- Local CPU inference is documented. Hosted demo services are not the production workflow.

### tiny-voca-ru references and conditions

- Model card: https://huggingface.co/egnch/tiny-voca-ru
- Code: https://github.com/yilbegan/tiny-voca-ru
- Dataset and provenance: https://huggingface.co/datasets/egnch/tiny-voca-ru-dataset
- The model card states Apache-2.0 for code and weights. The dataset is CC BY 4.0.
- The dataset card records its composition and provenance, including Common Voice source text marked CC0 and synthetic speech generated with Qwen3-TTS 1.7B. Keep the dataset card and attribution records with the exact model revision.
- The ONNX model is approximately 21.4 MB and supports two profiles, F and M. The model card reports fast CPU inference.
- The dataset itself is approximately 2.39 GB. JO does not need to download the dataset to run inference; download only the model and required runtime assets.
- The model's two voices are neutral synthetic profiles. Do not assume they provide expressive child or elderly performances without audition.

## Not approved as ready-to-use commercial voices

- **Shtorm-PocketTTS-RU:** the model card states CC BY 4.0 and describes Russian synthesis using a short reference recording. However, the model does not provide a fully documented, pre-cleared fixed Russian character voice for JO. Any reference recording has its own rights and requires explicit permission from the speaker for synthetic voice generation and commercial publication. Treat the engine as conditional research only until a suitable reference recording and written rights release are secured. Model: https://huggingface.co/ArtShtorm/Shtorm-PocketTTS-RU
- **Mat-TTS v1:** do not use for monetised JO. Its published licence is CC BY-NC-SA 4.0, inherited from the RUSLAN corpus. Model: https://huggingface.co/matreek/mat-tts-v1
- **Vosk TTS Russian multispeaker:** although the model repository declares Apache-2.0, its card identifies named source voices as well as artificial voices without providing a sufficiently clear full voice-recording rights chain for JO commercial publication. Do not treat the repository code/weight licence alone as clearance. Research only pending provenance and speaker-rights confirmation. Model: https://huggingface.co/alphacep/vosk-tts-ru-multi
- **UtrobinTTS low-multispeaker:** the repository declares Apache-2.0 and provides female/male speaker IDs, but the available model card does not establish a sufficiently complete voice-data and training-source rights chain. Research only until that is documented. Model: https://huggingface.co/utrobinmv/tts_ru_free_hf_vits_low_multispeaker
- Ruslan Piper voice: its model card identifies CC BY-NC-SA 4.0 dataset terms. Do not use for monetised JO without separate written permission covering the intended use.
- Silero Russian models: the Silero model repository states that its models are under CC-NC-BY, except for the base CIS TTS models under MIT. Do not treat ordinary Russian multi-speaker models as commercially cleared. Do not assume the MIT exception applies to the Russian voice set.
- RHVoice Lab voices: RHVoice Lab voices are generally CC BY-NC-ND 4.0 unless specific integration permission is obtained. Do not use without written permission.
- Community Piper voices: do not approve a model merely because its repository code is MIT or Apache. Verify speaker consent, dataset provenance, model card, training chain and redistribution terms. If provenance or speaker rights are absent, mark RESEARCH ONLY.

## Character allocation

Do not assign a permanent character identity based on a model's name or gender label alone. Audition the seven profiles using the same Russian test pack and evaluate the actual sound.

The initial cast needs six recurring voices: father, mother, boy, girl, grandmother and grandfather, plus one or two occasional characters. Seven profiles across three model families are a stronger shortlist, but they are not guaranteed to sound like seven distinct actors. In particular, two male and two female profiles from tiny-voca-ru and TeraTTSv2 must be compared against the Piper voices, not assumed to be distinct enough.

Claude may prepare audition files only after the user approves model downloads and installation. It may propose temporary allocations after listening. It may suggest reusing a model for more than one character only if the voices remain distinguishable in a full scene and the user approves. Small changes in speed or pitch do not create a genuinely different actor. Do not make permanent assignments without user approval.

The preferred long-term solution is a cast of six genuinely distinguishable voices with documented commercial rights, or original performances from consenting voice actors with written commercial releases. Do not clone a real person's voice without explicit informed permission covering synthetic voice generation and publication.

## Local-first implementation requirements

1. Use local inference after models are downloaded. Do not call a hosted free TTS website or API for every line.
2. Pin exact runtime versions and model revisions. Do not silently update weights.
3. Store model files outside Git unless the user explicitly approves committing large binary files. Do not add model weights to the repository by default.
4. Keep a local model manifest containing model ID, source URL, revision/commit, SHA-256, file size, model-card copy, dataset licence, base model, commercial status, attribution and date checked.
5. Retain each model card and all applicable licence/attribution notices beside the downloaded model.
6. Generate each line to a local WAV file using a stable dialogue ID and character ID. Never rely on a temporary browser session or remote quota.
7. Cache successful outputs. Re-synthesise only when approved spoken text, voice, pronunciation or direction changes.
8. Log engine errors, model-not-found errors, invalid text, timeout and audio validation failures separately. A failed generation must not silently substitute a different character voice.
9. Provide a deterministic fallback: retry once locally, then report the exact failure and keep the previous approved take. Never fall back to an unapproved online voice.
10. Use an audition script with neutral, question, playful, irritated, affectionate, surprised and quiet emotional lines. Listen to the generated WAV files before approving a voice.
11. Do not download candidate models automatically. Check actual disk space, model size, RAM and CPU requirements, then obtain user approval before downloading.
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
- The code, model, voice assets and dataset terms have been checked separately.
- Commercial use is permitted for the intended JO use, with required attribution recorded.
- The user has approved the audition.
