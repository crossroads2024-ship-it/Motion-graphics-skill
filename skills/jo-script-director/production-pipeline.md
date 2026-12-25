# JO Studio Production Pipeline

## Objective

A single, controlled pipeline for story, Russian dialogue, voice performance, 2D animation, editing and release. The pipeline is designed for original black-and-white family sitcom production with low recurring costs.

## 1. Project structure

Use one project folder per episode:

- PROJECT.md: premise, audience, target duration, decisions and approvals.
- PROGRESS.md: current phase, completed work, blockers and one next action.
- LOG.md: dated record of meaningful changes.
- bible/: approved character and continuity references.
- script/: natural draft, approved production script and dialogue-only export.
- audio/: auditions, approved voices, dialogue takes, edited lines and final mix.
- storyboard/: beat sheet, shot list, thumbnails and timing.
- art/: model sheets, expressions, mouth shapes, props and backgrounds.
- animation/: scene files, rigs and reusable assets.
- renders/previews/: contact sheets and low-resolution previews.
- renders/final/: versioned approved exports.
- licences/: model, voice, font, music and asset licence evidence.

Never overwrite an approved final. Version new renders.

## 2. Workflow and approval gates

### Phase A: Story brief

Define premise, lead character, objectives, conflict, emotional shift, ending and target duration. Analyse any supplied references for transferable craft only.

Gate: user approves the premise and story direction.

### Phase B: Natural dialogue

Draft Russian directly in Russian. Apply the JO Script Director, Russian dialogue guide, idiom audit and comedy guide. Do not add TTS directions until the words pass.

Gate: user approves the natural dialogue.

### Phase C: Production script

Apply the script template. Add line IDs, objectives, subtext, performance direction, animation cues and clean dialogue-only export. Mark unresolved idioms and native-review needs honestly.

Gate: user approves the production script.

### Phase D: Voice auditions and audio

Test suitable no-cost or local engines using the same audition pack. Confirm code, model, voice and dataset licensing before commercial use. Select provisional character voices only after listening to multiple lines.

Generate a short test scene before bulk generation. Check pronunciation, acting, consistency and editing effort. Do not assume a script direction can be realised by a TTS engine.

Gate: user approves the voice test and audio direction.

### Phase E: Visual development

Create or update character model sheets, expression sheets, mouth shapes, props and backgrounds. Define line weight, grayscale values, shadows and framing. Select the animation tool based on a working pilot, not feature claims.

Gate: user approves the character look and pilot approach.

### Phase F: Storyboard and animatic

Build a shot list and timed storyboard. Use the approved dialogue audio as the timing source. Create a rough animatic with still poses and temporary mouth shapes. Check comic timing, shot order, reaction holds and total duration.

Gate: user approves the animatic.

### Phase G: Animation pilot

Complete one 30 to 60 second scene with reusable rigs, lip sync, facial acting, camera cuts, props and final sound. Test revisions and export.

Gate: user approves the pilot quality and the production method before scaling to a full episode.

### Phase H: Episode production

Animate in manageable scenes. Review contact sheets and low-resolution previews after meaningful changes. Check character consistency, screen direction, mouth sync, sound joins and visual staging.

Gate: user approves the full low-resolution preview before final rendering.

### Phase I: Final mix and release

Check the final dialogue, music and effects. Measure technical audio properties and inspect the video export. Confirm licences and credits. Deliver a versioned file and update PROGRESS.md and LOG.md.

Gate: user approves final render and publication.

## 3. Approval discipline

Approval of one phase does not approve later phases. Never spend money, activate paid credits, publish, deploy or overwrite production assets without explicit approval.

Use these statuses:
- NOT STARTED
- IN PROGRESS
- NEEDS USER APPROVAL
- REVISE
- PASS
- HOLD

## 4. Low-cost and local-first policy

- Do not use ElevenLabs as a default or require ElevenLabs credits.
- Prefer local or free tools where quality and licensing are adequate.
- Check disk space, RAM, CPU/GPU and setup requirements before downloading large models.
- Do not install packages, models or extensions without explaining material size, requirements and risks.
- Avoid subscriptions unless the user explicitly approves them.
- Keep model weights and generated voice files local where practical.
- Do not upload private voice samples or family assets to third-party services without permission.

## 5. Asset and licensing control

For every external asset, record source, author, licence, attribution, date accessed and intended use. Separate reference-only material from assets cleared for publication.

For AI voices and local TTS, separately verify the code licence, model weights, voice assets, dataset terms and commercial-use conditions. Do not infer commercial permission from a repository's code licence.

## 6. Quality control

Check the whole scene, not just isolated frames or lines:
- story clarity and comic payoff;
- idiomatic Russian and correct English;
- character-specific performance;
- pronunciation and audio joins;
- face and model consistency;
- lip sync against the final audio;
- eye lines, staging and screen direction;
- timing, pauses and reaction shots;
- black-and-white contrast and line quality;
- export resolution, frame rate, duration and audio integrity;
- licence and attribution completeness.

A numerical audio analysis is not a substitute for listening. A storyboard is not proof of animation quality. A rendered frame is not proof of a working scene.

## 7. Pilot-first production economics

Do not scale until one representative pilot scene proves:
- the chosen voice workflow is affordable and repeatable;
- the character rigs are reusable;
- Russian lip sync is sufficiently accurate;
- revisions are manageable;
- the scene looks coherent at final viewing size;
- the production time per finished minute is understood.

Record actual time, file size, tool requirements and failure points. Use measured results to decide the next investment.
