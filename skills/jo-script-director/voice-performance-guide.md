# JO Voice Performance and TTS Direction Guide

## Purpose

Improve the perceived acting quality of JO's voices, not merely the technical cleanliness of generated audio. A line can have correct pronunciation and still sound emotionally false, monotonous or synthetic.

This guide is provider-neutral. Never assume a feature exists until the chosen engine and version have been tested.

## 1. Performance before settings

For every important line, define:
- what the character wants from the listener;
- what they are trying not to reveal;
- the emotional state and any change during the line;
- the key information word;
- the intended phrase contour;
- pace, pause and vocal energy;
- the physical action happening while speaking.

Use playable direction, not vague labels.

Weak: "Happy, excited."

Better: "He has just realised his son is trying to speak English. He leans in, tries to contain his excitement, starts quietly, then brightens on the final phrase."

Weak: "Sad."

Better: "She wants to sound normal, but the thought catches her. Let the breath shorten, soften the final word and leave a beat before the reply."

Do not over-direct every ordinary line. Focus on the lines where performance changes meaning.

## 2. Separate five different controls

Do not confuse:
1. Pronunciation: correct sounds, names, lexical stress and articulation.
2. Prosody: pitch contour, phrase stress, rhythm and intonation.
3. Acting: intention, emotional transition, subtext and relationship.
4. Audio quality: noise, clipping, room tone, loudness and consistency.
5. Editing: timing, pauses, clip joins, overlap and final mix.

A tool that improves one does not automatically solve the others.

## 3. Character voice identity

Create a baseline voice card for each character after actual voice tests. Record:
- chosen engine and exact model/version;
- voice ID or local voice name;
- language and supported accent;
- baseline speed, pitch and volume;
- perceived age and vocal texture;
- articulation and speaking rhythm;
- emotional range that the voice can perform convincingly;
- known mispronunciations and workarounds;
- licence and commercial-use status.

Do not assign a final voice identity based only on a model description. Generate the same neutral, playful, irritated, affectionate and surprised test lines for every candidate. Listen on headphones and ordinary speakers.

The voice must be distinguishable by performance and sound, not merely by pitch-shifting one identical voice into four characters.

## 4. Russian pronunciation protocol

For each episode:
- check names, surnames, place names and uncommon words;
- mark lexical stress only where ambiguity or a known engine error makes it useful;
- keep punctuation natural;
- test homographs and words whose stress changes meaning;
- listen for consonant clarity, vowel reduction and unnatural foreign stress;
- keep a reusable pronunciation dictionary with approved spellings or engine-specific phoneme instructions.

Do not use Cyrillic stress marks or phonetic respelling in the final spoken text unless the chosen engine requires it and the export clearly separates engine text from canonical dialogue.

## 5. Direction format

Use this compact direction block for performance-critical lines:

- Objective: what the character wants.
- Subtext: what they are hiding or not saying.
- Emotional beat: what changes during the line.
- Contour: rising, falling, fall-rise, rise-fall or a specific movement.
- Focus: the word or phrase carrying the contrast.
- Pace: measured, conversational, brisk or deliberately slow.
- Pause: location and dramatic purpose.
- Vocal texture: warm, dry, breathy, firm, restrained, strained or neutral.
- Physical cue: face, eyes, head, posture or gesture.
- TTS implementation: exact supported controls or a stated approximation.

The direction must be achievable. If the engine cannot execute a requested contour, say so and choose a practical fallback.

## 6. Human recording first, TTS second

For the first JO pilot, prefer human performance recorded on an available phone. Natural acting, timing and emotional connection matter more than studio equipment.

Recording protocol:
1. Choose a quiet, soft-furnished room. Turn off fans, television and other avoidable noise.
2. Use the same phone, recording app, room and microphone position for the session where possible.
3. Place the phone on a stable surface or stand. Keep the microphone a consistent distance from the performer and out of direct breath blasts.
4. Record one character at a time where practical. Keep separate raw files for each line or clearly marked take.
5. Record at the highest practical uncompressed quality available. WAV is preferred if the phone supports it; otherwise retain the original file without repeated conversion.
6. Record at least two or three takes of emotionally important lines. Include a short natural pause before and after each take.
7. Do not apply noise reduction, compression, pitch correction or speed changes during capture. Preserve untouched originals.
8. Label files with episode, scene, dialogue ID, character and take number.
9. Listen back on headphones. Re-record lines with clipping, room echo, handling noise or inconsistent distance.
10. Obtain clear permission for the intended use of each performer's voice. Obtain appropriate guardian permission for minors. Keep private recordings local unless an upload is approved.

A native Russian reviewer should check pronunciation, stress, natural phrasing and performance. If review is not yet available, mark the take provisional rather than approved.

Use TTS only as a fallback or controlled comparison when human recording is unavailable or unsuitable. Never split every line into tiny fragments. Segmentation can damage coarticulation, room tone and emotional continuity.

## 7. Free and local tool policy

JO must not depend on ElevenLabs or another paid subscription unless the user explicitly changes that constraint. Do not propose paid credit usage as the default path.

Candidate engines may include Silero TTS, RHVoice, xVibePocketTTS, Dialogs-RU VITS2, Glasvo or browser/system voices. Treat these as candidates, not approved production engines.

Before recommending a model for commercial production, verify separately:
- repository code licence;
- model-weight licence;
- voice and speaker-data licence;
- dataset provenance and restrictions;
- third-party dependency licences;
- attribution, redistribution and commercial-use terms.

An MIT code licence does not automatically license model weights, voice recordings or training data. If any material term is unclear, mark the engine as research-only until resolved.

## 7A. JO's verified local Russian TTS starter library

Read tts-voice-library.md before selecting or generating a JO synthetic voice. The current Piper commercial-use guidance lists three Russian medium candidates whose training chains permit commercial use: ru_RU-denis-medium (CC0), ru_RU-dmitri-medium (CC0 dataset, with CC BY 4.0 attribution for its hifi_tts_92 base), and ru_RU-natasha-medium (CC BY 4.0, with attribution). Preserve the exact model cards and confirm the downloaded model revision matches the current training chain. This is a three-voice starter set, not a complete six-to-eight-character cast.

Do not use Ruslan for monetised JO output under its CC BY-NC-SA dataset terms. Do not treat ordinary Silero Russian models or RHVoice Lab voices as commercially cleared; their published terms include non-commercial restrictions. Community voice models require separate provenance and speaker-permission checks.

Use a pinned local Piper installation and cached local model files so generation does not depend on a hosted service, API quota or temporary free tier. Check available disk space before downloading models. Do not add large model weights to Git by default. Never silently substitute a different model when generation fails.

## 8. Voice audition protocol

Use the same test pack for each candidate engine:
- neutral everyday statement;
- short question;
- playful teasing line;
- irritated but controlled line;
- affectionate line;
- surprised reaction;
- quiet emotional line;
- one line containing a name and a stress-sensitive Russian word.

Score each take from 1 to 5 for:
- Russian naturalness;
- intelligibility;
- prosodic variation;
- emotional credibility;
- consistency across lines;
- suitability for the character;
- editing effort required.

Keep the actual generated files and settings. A high score from one sentence is not sufficient. Test several lines and listen to the complete exchange.

## 9. Audio quality control

Check:
- clipped peaks and distortion;
- background hiss, hum and artefacts;
- unnatural breaths or missing breath opportunities;
- inconsistent loudness between lines;
- audible edits and abrupt room-tone changes;
- unnatural gaps or rushed joins;
- excessive pitch shifting or speed changes;
- voice intelligibility over music and effects.

Do not use a universal loudness target without considering platform, dialogue-first mix and delivery format. Record the measured integrated loudness and true peak of the actual export. Do not claim audio was heard or approved if it was only analysed numerically.

## 10. JO Voice Finisher

The local JO Voice Finisher is an editing utility, not a TTS generator or an acting engine. It can help trim, arrange and adjust phrase-level clips. It cannot infer emotional intent, produce native intonation or guarantee natural joins.

Use it only after checking its current README and the user's installed Python and FFmpeg setup. Do not claim it has been tested on the user's machine unless that has happened.

## 11. Approval states

Report separately:
- VOICE DESIGN: provisional / selected / approved.
- TTS GENERATION: not started / test / episode draft / final.
- PERFORMANCE REVIEW: not heard / reviewed / approved / revise.
- AUDIO TECHNICAL QA: not checked / pass / hold.
- LICENCE REVIEW: not checked / cleared / unresolved.

A technically clean file is not necessarily a good performance. A script direction is not proof of the sound.
