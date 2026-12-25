# JO Animation Execution Playbook

## Purpose

Turn approved JO scripts and storyboards into precise, repeatable animation work that can be executed by the actual project tools. This playbook connects acting intention, visual comedy, shot design, rig capabilities, frame timing, preview generation and evidence-based revision.

This is a production method, not a claim that the current Python rig already supports every action described here. Claude must inspect the actual project files and prove which controls exist before writing executable instructions. Where a capability is missing, report it and propose the smallest safe extension. Never pretend that a written direction has been animated.

## 1. Production hierarchy

Use this order:

1. Approved story and dialogue.
2. Character objective, thought and emotional change.
3. Visual beat and audience information.
4. Shot design and staging.
5. Key poses and timing.
6. Actual rig or drawing implementation.
7. Preview and review.
8. Correction and verification.

Do not begin by adding random movement, camera zooms or mouth flaps. Every movement must communicate thought, action, relationship, comedy or spatial continuity.

## 2. Mandatory preflight: inspect the real animation project

Before proposing implementation, Claude must locate and inspect the actual project. Search the workspace, not just this skill repository.

Identify:
- project root and entry-point scripts;
- animation/rendering scripts and dependencies;
- scene and timeline representation;
- character asset folders and naming conventions;
- rig hierarchy, pivots, parent-child relationships and transforms;
- supported pose, expression, eye, brow, mouth, hand and body controls;
- camera and layer controls;
- audio import, waveform or timing support;
- frame rate, canvas size, aspect ratio and export settings;
- preview, contact-sheet and validation commands;
- known bugs, incomplete functions and TODOs.

Read the relevant code and configuration. Trace at least one real scene from input assets through rendering. If the rig is not present in the accessible workspace, stop implementation and report exactly what is missing. Do not substitute an invented rig API.

Create an **Animation Capability Map** with these columns:
- capability;
- existing implementation;
- source file and function/class;
- supported input/control;
- limitations;
- evidence of successful test;
- status: VERIFIED / PARTIAL / MISSING / NOT TESTED.

Separate documented capability from tested capability. A function existing in code does not prove it works. Run only safe, non-destructive tests. Do not overwrite approved assets or install packages without permission.

## 3. Character acting: animate the thought

For every important beat, define:
- what the character wants;
- what they are thinking but not saying;
- what changes internally;
- what the audience should notice;
- the visible action that communicates the change;
- what the listener does in response.

Use the smallest readable movement that expresses the thought. Examples:
- realisation: eyes stop, pupils shift to the relevant object, then the head follows;
- suspicion: eyes narrow or move sideways before the head turns;
- embarrassment: gaze drops, shoulders draw in, mouth compresses, response is delayed;
- affection: facial tension softens, eyes settle on the other person, posture opens;
- defensive denial: quick answer, brief eye contact, then gaze breaks;
- irritation: stillness or jaw tension before a controlled movement;
- surprise: attention snaps to the source, then the body catches up;
- uncertainty: incomplete gesture, hesitation, eyes search the other character;
- resolve: gaze steadies, posture becomes more deliberate, action begins.

Do not apply all signals at once. Select two or three cues that match the character and shot. Avoid generic blinking, constant bobbing and repeated head nods.

## 4. Character-specific performance grammar

Use the series bible as the authority. The following are acting hypotheses to guide staging, not permission to change canon.

- **Диас:** defensive restraint, short reactions, downward or sideways glances, small posture changes, reluctant eye contact, then a meaningful action when he decides.
- **Амина:** alert observation, confident stillness, quick eye shifts, controlled smirk, precise hand movement, a small lean when she spots an opportunity.
- **Джонатан:** warm and playful, expressive brows, open gestures, occasional comic overconfidence, then visible softening when emotion reaches him.
- **Айжан:** composed economy, measured looks, small gestures with clear intent, dry reaction rather than exaggerated mugging.
- **Бабушка and дедушка:** do not assign generic elderly mannerisms. Build performance from their approved character profiles and actual story needs.

A character must remain recognisable when silent. Avoid making all characters use the same blink timing, head bob, smile or reaction pose.

## 5. Visual comedy grammar

Select a mechanism deliberately. Do not force every mechanism into every scene.

### Contrast
Stage two different behavioural responses in the same frame: one character animated or overconfident, the other controlled and unimpressed. Let the contrast be readable before cutting.

### Escalation
Each successive beat must change the situation, increase a specific pressure or reveal new information. Escalation is not simply larger gestures or louder facial expressions.

### Sceptical reaction
Hold the listener's gaze or neutral face long enough for the audience to register the judgement. A small brow shift or eye movement can be stronger than a large reaction.

### Status reversal
Use blocking and eyelines to show who currently controls the exchange. A character may begin physically dominant, then lose control through a pause, glance, prop or calm reply. Do not rely on camera angle alone.

### Visual contradiction
Show the setup clearly, direct the audience's attention to the relevant object or action, then reveal the contradiction. Keep the prop visible and spatially continuous.

### Misdirection and reveal
Let the audience form a plausible expectation, then reveal the missing information through a reaction, insert or changed framing. Do not hide information the audience needs to understand the joke.

### Silent beat
A silent reaction should have an internal action: notice, understand, judge, decide, conceal or refuse. Do not insert empty silence.

### Callback
Repeat a recognisable pose, prop or framing with a changed meaning. The later use must add information, not merely repeat the image.

## 6. Shot design and visual clarity

Every shot must have a purpose. Choose framing based on what the audience needs to read:

- **Wide / establishing:** geography, entrances, who is present, prop placement.
- **Two-shot:** relationship, conflict, status contrast, shared reaction.
- **Medium:** conversational action, gesture and prop handling.
- **Close-up:** meaningful thought or emotional change, not routine coverage.
- **Insert:** an object, phone screen, written note or physical detail essential to the gag.
- **Over-the-shoulder:** eyeline and relationship, when it clarifies rather than clutters.
- **Reaction shot:** the listener's response is part of the joke or emotional beat.

For each cut, state why the new framing improves information or timing. Avoid cutting after every line. Keep screen direction, eyelines, prop hand and character positions continuous.

## 7. Key-pose method

Do not animate from vague prose. For every significant action, define:

1. **Start pose:** body orientation, head angle, gaze target, expression, hands and prop state.
2. **Anticipation:** a small preparation when it helps the action read.
3. **Action:** the main movement and its intended path.
4. **Contact or accent:** the moment of touch, reveal, stop, point or emphasis.
5. **Follow-through:** secondary movement that settles naturally.
6. **End pose:** stable pose that communicates the new state.
7. **Hold:** the time the audience needs to read the pose or laugh.

Use pose-to-pose blocking first. Review silhouettes and timing before adding in-betweens. A pose must read in silhouette and at phone size.

## 8. Timing and frame notation

Use the project's actual frame rate. If it is not known, inspect configuration and report it; do not assume 24 or 30 fps.

Record time in seconds and frames where possible. Distinguish:
- anticipation;
- primary movement;
- settle/follow-through;
- reaction delay;
- comedy hold;
- dialogue pause;
- transition.

Do not prescribe universal fixed timings. Use a first-pass estimate, then tune from the animatic and rendered preview. A hold is justified when it lets the viewer notice a change, anticipate a response or enjoy a comic contradiction. End it when the thought or laugh has landed.

For dialogue, audio is the timing authority after approval. Never stretch or shorten dialogue to fit arbitrary mouth animation. Adjust shot duration and nonverbal beats around the locked audio.

## 9. Facial acting, eyes and mouth

Facial performance hierarchy:
1. eye target and gaze change;
2. brows and eyelids;
3. head angle and tilt;
4. mouth shape and jaw;
5. cheek or secondary facial motion.

Do not animate the mouth in isolation when the thought is in the eyes.

Use the approved viseme set and actual rig capability. Russian lip sync must be checked against the waveform and spoken syllables. Automatic alignment is a starting point. Correct:
- visible bilabial closure for М, Б and П where appropriate;
- lip-to-teeth contact for Ф and В;
- open, rounded and spread vowel families;
- coarticulation between neighbouring sounds;
- stressed syllable emphasis;
- natural rests and pauses.

Do not map each written Russian letter to a separate mouth pose. Do not claim phoneme-level precision unless the implementation has been tested. During listening shots, close the mouth unless the character is breathing, reacting or speaking.

## 10. Hands, props and contact

Every prop interaction needs a continuity record:
- initial holder and location;
- hand used;
- pickup path;
- contact point;
- transfer moment;
- new holder;
- final resting place;
- whether the prop remains visible.

Animate the hand and prop as a connected action. Establish contact before the prop moves. Avoid floating objects, changing hands between cuts, intersecting fingers or a prop teleporting between positions.

For important contact, use a dedicated insert or a clear medium shot. Do not hide a confusing transfer with a fast cut.

## 11. Body mechanics and overlap

Use anticipation, arcs, weight shift, overlap and follow-through only where the action needs them. Keep the centre of gravity believable. A seated character should not slide while the torso or arms move. Head, neck and shoulders should not rotate as a single rigid block unless intentionally stylised.

Use stepped blocking for comic poses and controlled easing for emotional or natural movement. Avoid uniform linear motion for every action. Do not add secondary motion to every frame.

## 12. Camera and composition

Camera movement must be motivated by information, attention or emotional emphasis:
- static frame for a strong pose, awkward silence or controlled reaction;
- cut-in for a newly important thought or object;
- pan or reframing to follow a meaningful action;
- push-in only when emotional or comic emphasis genuinely increases;
- pull-back when the reveal depends on context or contrast.

Do not zoom to compensate for weak acting. Do not move the camera and character simultaneously unless the movement is planned and tested.

For 9:16 vertical delivery:
- compose natively for portrait;
- keep faces, hands and important props within safe areas;
- use vertical depth for staging, not empty black bands;
- maintain readable separation between characters;
- test all captions and phone content at actual phone size;
- do not crop meaningful gestures or eyelines.

## 13. Dialogue staging and listener reactions

For each exchange, map:
- speaker;
- listener;
- who holds the visual focus;
- whether the speaker or listener carries the joke;
- whether the shot should stay on the speaker or cut to the listener;
- what changes during the line;
- whether the reaction starts before the line ends;
- whether silence follows.

Do not automatically show the speaker for every line. Sometimes the listener's face makes the line funnier. Sometimes staying on the speaker reveals a concealed thought. State the reason for the choice.

## 14. Shot execution sheet

Create one row per shot with these fields:

- scene ID and shot ID;
- purpose and comedy/emotional mechanism;
- estimated duration in seconds and frames;
- framing, lens/scale if supported, camera position and movement;
- screen direction and character blocking;
- start pose for each visible character;
- dialogue IDs and locked audio timing;
- facial expression and gaze target;
- hand/prop state and action;
- anticipation, action, accent and settle;
- listener reaction;
- mouth-sync requirement;
- start and end pose;
- hold and transition;
- actual rig controls required;
- asset dependencies;
- implementation status;
- preview path or evidence;
- review notes and verified fix status.

A shot is not implementation-ready if a key action, holder, eyeline, pose or required rig control is unspecified.

## 15. Rig capability mapping and implementation discipline

Translate each shot direction into controls that actually exist. Maintain a mapping table:

| Direction concept | Actual rig control | Units/range | Tested? | Limitation |
|---|---|---|---|---|
| head turn | inspect and map | actual units | yes/no | state |
| eye target | inspect and map | actual units | yes/no | state |
| brow pose | inspect and map | actual units | yes/no | state |
| mouth/viseme | inspect and map | actual IDs | yes/no | state |
| arm/hand gesture | inspect and map | actual joints/layers | yes/no | state |
| body lean | inspect and map | actual transform | yes/no | state |
| prop attachment | inspect and map | actual parent/anchor | yes/no | state |
| camera move | inspect and map | actual transform | yes/no | state |

Do not invent function names, JSON fields, keyframe syntax, command-line flags or numeric ranges. Cite the exact source file and function/class for every claimed control.

If a required action is unsupported:
1. mark it MISSING or PARTIAL;
2. show the smallest required rig change;
3. explain risk to existing scenes;
4. propose a test scene;
5. ask before changing core rig architecture or approved assets.

Prefer a small adapter layer that maps stable shot-direction commands to existing rig controls. Do not rewrite the rig to match a speculative schema.

## 16. Preview and iteration loop

Use this loop for every scene:

1. Validate asset paths, dialogue IDs, rig controls and scene settings.
2. Render blocking poses or a storyboard animatic.
3. Review staging, silhouette, eyelines and prop continuity.
4. Add timing and primary motion.
5. Render a low-resolution motion preview.
6. Review once without sound for visual comprehension.
7. Review with sound for acting and lip sync.
8. Review at phone size for composition and readability.
9. Record issues with timecode, evidence, impact, correction and status.
10. Fix highest-impact defects first.
11. Render a new version and compare against the previous preview.
12. Mark a correction VERIFIED only after inspecting the new output.

Preserve approved source assets and previous renders. Never overwrite the only copy. Do not render a full episode while the pilot scene or animation system remains unproven.

## 17. Automated checks and human review

Automate deterministic checks where the project supports them:
- missing image/audio assets;
- invalid scene or character IDs;
- unsupported rig control references;
- out-of-range frame numbers;
- missing dialogue IDs;
- inconsistent frame rate or canvas dimensions;
- render failures and missing output;
- unexpected blank frames;
- audio duration mismatch;
- output file integrity.

Human review remains mandatory for:
- natural acting;
- comic timing;
- emotional truth;
- character distinction;
- whether a gesture reads correctly;
- whether the gag is comprehensible;
- Russian lip sync and pronunciation;
- visual quality at phone size.

A successful render command is not an animation quality PASS.

## 18. Reference-video analysis and originality

When the user supplies or refers to an animation reference:
- confirm the actual video is accessible;
- inspect the complete relevant sequence, not just a still or summary;
- record exact observed techniques and timecodes;
- distinguish observed facts from interpretation;
- extract transferable principles such as contrast, reaction timing, escalation, shot/reverse-shot rhythm, facial acting, pose clarity and vertical composition;
- apply those principles to JO's own characters, story and visual identity;
- do not copy character designs, dialogue, exact staging, signature gags, shot sequences, music or distinctive protected expression.

If the reference video is unavailable in the current context, do not pretend to remember precise shot details. Use only documented general principles and ask for the clip again if exact analysis is necessary.

## 19. Resource and safety limits

- Use the existing JO Python rig and current tools first.
- Do not install new software, packages, plugins or models without explicit approval.
- Check disk space, memory, CPU/GPU and download size before any install or download.
- Respect the currently reported low disk headroom until it is rechecked.
- Do not upload private family assets or voice recordings to external services without approval.
- Do not use paid APIs, subscriptions or credits without approval.
- Do not change approved dialogue, character designs, story canon, music or final assets without approval.
- Keep source files, previews and final renders versioned.

## 20. Animation status vocabulary

- RIG AUDIT: NOT STARTED / IN PROGRESS / VERIFIED / PARTIAL / BLOCKED
- SHOT PLAN: DRAFT / READY FOR BLOCKING / APPROVED
- BLOCKING: NOT STARTED / IN PROGRESS / REVIEW
- MOTION PREVIEW: NOT RENDERED / RENDERED / REVIEWED
- ACTING: NOT REVIEWED / REVISE / PASS
- PROP CONTINUITY: NOT REVIEWED / REVISE / PASS
- LIP SYNC: NOT TESTED / FIRST PASS / MANUALLY REVIEWED / PASS / HOLD
- PHONE-SIZE REVIEW: NOT TESTED / PASS / REVISE
- ANIMATION: NOT READY / IN PROGRESS / HOLD / PASS

## 21. Definition of done

A scene is ANIMATION PASS only when:
- all important actions are readable and motivated;
- character acting communicates the intended thought and emotional change;
- character-specific performance is recognisable;
- poses and silhouettes read at phone size;
- camera and cuts clarify rather than distract;
- prop and spatial continuity hold;
- comic and emotional pauses land;
- approved audio and Russian lip sync are reviewed;
- no missing assets or rig controls remain;
- a complete preview has been inspected with and without sound;
- all high-priority review issues are verified fixed;
- the user has approved the scene.

Do not claim ANIMATION PASS based on a storyboard, a single still, an unviewed render or a successful code execution.
