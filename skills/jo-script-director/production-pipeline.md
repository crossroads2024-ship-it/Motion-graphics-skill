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

### Phase B0: Story logic and continuity audit

Before dialogue polishing, create a beat-by-beat outline and a continuity ledger. Record chronology, each character's objective and knowledge, who initiates each important action, who is responsible for it, prop ownership or control, pronoun referents, and the cause and consequence of each beat.

Read the scene in sequence as a first-time viewer. Verify that plans, dates, calls, messages, entrances, exits and physical actions do not contradict one another. Every reply must connect to the preceding line or visible action. Check that the stage directions can physically happen as written. Resolve unclear agency, missing motivation, knowledge gaps and unexplained changes of plan before writing or approving the dialogue.

Gate: STORY LOGIC PASS. Any unresolved contradiction or unclear causal link means REVISE and blocks the dialogue gate. Record the exact issue and smallest proposed correction; do not silently change approved material.

### Phase B: Natural dialogue

Draft all dialogue directly in Russian. Apply the JO Script Director, Russian dialogue guide, comedy guide and idiom audit. Run the mandatory Russian-only scan and manual inspection of every spoken line and audience-facing text element. Check grammar, syntax, idiom and conversational naturalness. Any foreign-language wording or unresolved material language issue fails the gate. Do not add TTS directions until the words pass.

Gate: Russian-only compliance and Russian editorial checks PASS; user approves the natural dialogue.

### Phase C: Production script

Apply the script template. Add line IDs, objectives, subtext, performance direction, animation cues and clean dialogue-only export. Mark unresolved idioms and native-review needs honestly.

Gate: user approves the production script.

### Phase D: Human voice recording and audio

For the first JO pilot, record the approved dialogue using available performers and a phone in a quiet room. Keep the original unprocessed recordings, make several takes of performance-critical lines, and label every file by scene, dialogue ID, character and take. Maintain consistent microphone distance and record separate tracks where practical.

Obtain written permission for the intended use of each performer's voice. For minors, obtain appropriate parent or guardian permission. Keep recordings local unless the user approves an upload.

Arrange a native Russian review of pronunciation, stress and conversational naturalness. Do not mark the Russian or performance as approved before the review and listening pass. Use free/local TTS only as a fallback or comparison, with separate licence checks for code, model, voice and dataset.

Gate: user approves the selected takes and audio direction; native Russian review status is recorded separately.

### Phase E: Visual development

Create or update character model sheets, expression sheets, mouth shapes, props and backgrounds. Define line weight, grayscale values, shadows and framing. Select the animation tool based on a working pilot, not feature claims.

Gate: user approves the character look and pilot approach.

### Phase F: Storyboard and animatic

Build a shot list and timed storyboard. Use the approved dialogue audio as the timing source. Create a rough animatic with still poses and temporary mouth shapes. Check comic timing, shot order, reaction holds and total duration.

Gate: user approves the animatic.

### Phase G: Animation pilot

Complete one 30 to 60 second scene with reusable rigs, lip sync, facial acting, camera cuts, props and final sound. Use shot execution sheets mapped to verified rig controls. Test revisions and export. Review the preview with and without sound and at phone size. Do not report ANIMATION PASS from a storyboard or successful render command alone.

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
- Human-recorded dialogue on an available phone is the default first test. Do not install a new TTS engine or animation package before proving a need.
- Continue with the user's existing Python animation rig and current tools. Do not install OpenToonz, Synfig, Blender or other new animation software for the first pilot.
- Respect the reported 2.7 GB free disk space. Do not download large models, packages or asset libraries without checking actual size and obtaining approval.
- Prefer local or free tools where quality and licensing are adequate.
- Check disk space, RAM, CPU/GPU and setup requirements before downloading large models.
- Do not install packages, models or extensions without explaining material size, requirements and risks.
- Avoid subscriptions unless the user explicitly approves them.
- Keep model weights and generated voice files local where practical.
- Do not upload private voice samples or family assets to third-party services without permission.

## 5. Asset and licensing control

For every external asset, record source, author, licence, attribution, date accessed and intended use. Separate reference-only material from assets cleared for publication.

For AI voices and local TTS, separately verify the code licence, model weights, voice assets, dataset terms and commercial-use conditions. Do not infer commercial permission from a repository's code licence.

## 6. Animation execution requirement

Before detailed animation, read animation-execution-playbook.md and inspect the actual rig, scene format, controls, render path and preview workflow. Produce an Animation Capability Map that cites real source files and distinguishes VERIFIED, PARTIAL, MISSING and NOT TESTED. Translate shot directions only into controls proven to exist. If the rig is unavailable in the workspace, stop at the audit and request the project files. Never invent rig APIs or claim an action was animated when it was only described. Keep the user's existing Python rig and tools as the default; do not install new software or packages without approval.

## 7. Quality control

Check the whole scene, not just isolated frames or lines:
- story clarity and comic payoff;
- Russian-only compliance across dialogue and all audience-facing text;
- Russian grammar, idiom, syntax and conversational naturalness;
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

## 8. Pilot-first production economics

Do not scale until one representative pilot scene proves:
- the chosen voice workflow is affordable and repeatable;
- the character rigs are reusable;
- Russian lip sync is sufficiently accurate;
- revisions are manageable;
- the scene looks coherent at final viewing size;
- the production time per finished minute is understood.

Record actual time, file size, tool requirements and failure points. Use measured results to decide the next investment.

## 9. Existing-episode audit and revision loop

For an already-rendered episode, do not restart production or rewrite approved dialogue by default. Begin with an evidence-led audit.

1. Verify that the source video and audio are accessible. If not, stop and request a direct upload or another genuinely accessible source. Never claim to have reviewed unavailable media.
2. Preserve the original video, project files, audio and assets.
3. Watch the full episode for story and emotional comprehension, then review it shot by shot for acting, timing, staging, continuity and technical defects. Listen to the soundtrack separately.
4. Record every proposed change with timecode, evidence, impact, priority and verification status.
5. Separate must-fix defects from optional creative improvements. Do not equate stillness with poor animation or movement with quality.
6. Prioritise story clarity, performance, comic timing and audio continuity before decorative polish.
7. Fix the opening and ending only when the review shows that titles or end cards delay or interrupt the story.
8. For a confusing visual explanation, test a clearer visual arrangement at phone size before adding explanatory dialogue.
9. Revise in a new version using existing tools, rigs, art, music and assets wherever possible. Do not install new software or acquire paid services merely to complete a revision.
10. Render a lightweight preview, compare it against the original and review the complete revised cut. Mark each issue fixed only after the relevant section has been inspected in the new export.

Update the project log with decisions and actual changes. A review recommendation is not a completed edit. Do not alter approved dialogue, character canon, music or branding without explicit approval.

## 10. Vertical-format and comedy-reference application

For portrait episodes and Shorts, create the storyboard on a 9:16 canvas. Review the composition at phone size before detailed animation. Avoid a narrow landscape strip surrounded by large unused black areas unless that treatment is a deliberate creative decision. Captions must be readable without hiding facial expressions, mouths, hands or props.

When studying an animated comedy reference, extract transferable mechanisms rather than copying its expression: character conflict, escalating awkwardness, status reversal, contrast between personalities, close-up reactions and deliberate silent beats. Apply these mechanisms only where they fit JO's characters and story.

For each key exchange, check whether the audience can read the premise, follow the escalation and recognise the payoff. Plan the listener's reaction and the pause that lets the joke land. Do not impose a fixed formula or shorten a pause without evidence that it harms the scene.

