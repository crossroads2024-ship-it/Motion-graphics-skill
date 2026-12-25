# JO 2D Animation and Storyboard Direction Guide

## Purpose

Build a repeatable, expressive 2D family sitcom pipeline with a restrained production budget. The target is high-quality character acting, readable staging, comic timing and visual continuity, not maximum movement per second.

JO should use its own black-and-white visual identity. Study animation craft, not another show's protected designs or signature look.

## 1. Art direction

- Black-and-white as the core palette.
- Strong, consistent line weight and clear silhouettes.
- Expressive eyes, brows and mouth shapes.
- Controlled shadows and hatching; do not fill every surface with texture.
- Backgrounds should be recognisable but not compete with faces.
- Keep character proportions, head size, eye spacing, clothing shapes and key details consistent across shots.
- Use grayscale value separation so foreground characters remain readable.
- Design for the final screen size. Fine linework that disappears at phone resolution is not acceptable.

Create a model sheet before rigging:
- front, three-quarter, side and back views;
- neutral pose and scale reference;
- expression sheet;
- mouth/viseme sheet;
- hand and gesture sheet;
- clothing and prop references;
- approved line weight and shadow rules.

## 2. Animation approach

Recommended starting approach: 2D cutout rigs with hand-drawn corrections where necessary.

A cutout rig allows reusable head, torso, upper arm, forearm, hand, thigh, lower leg and foot elements. Use pivots and parent relationships so the body moves coherently.

Do not make the characters look like stiff puppets. Use:
- anticipation before a meaningful action;
- clear pose changes;
- overlap and follow-through;
- small head and torso shifts;
- eye darts and blinks with intention;
- hand gestures that support the line;
- holds for reactions and comic timing;
- occasional hand-drawn replacement frames for difficult acting.

Use full-body animation selectively. Many dialogue scenes need only head, eyes, brows, shoulders, hands and mouth.

## 3. Tool selection and resource constraints

Use the existing JO Python animation rig and current editing tools for the first pilot. The project audit confirms these are already reusable. Do not install OpenToonz, Synfig, Blender or another animation package merely because it offers more features.

The current machine has a reported 2.7 GB of free disk space. Treat that as a hard practical constraint until the user reports otherwise. Keep the pilot lightweight: reuse existing character drawings, rig code, music, logo and video quality checks. Create only the missing assets required for this scene.

Reconsider another animation package only if the pilot exposes a specific limitation that cannot reasonably be fixed in the current rig, and only after checking disk, memory, setup time and export compatibility.

## 4. Rig architecture

Build each character as reusable, named parts with clear pivots:
- head and neck;
- torso;
- upper and lower arms;
- hands;
- upper and lower legs;
- feet;
- brows and eyelids;
- eyes and pupils;
- mouth/jaw layer;
- optional hair and clothing layers.

Keep the hierarchy simple and document it. Avoid excessive bones or deformers until a shot demonstrates the need.

Create reusable poses:
- neutral stand;
- listening;
- speaking;
- pointing;
- shrugging;
- sitting;
- walking;
- leaning;
- surprised reaction;
- annoyed reaction;
- affectionate interaction.

Create reusable expression combinations, but allow manual adjustment. A library is a starting point, not a substitute for acting.

## 5. Mouth shapes and Russian lip sync

Build a compact viseme set based on visual mouth similarity, not one mouth drawing per Russian letter. A practical starting set:
- closed lips: М, Б, П;
- teeth/lip contact: Ф, В;
- open jaw: А and similar open vowels;
- mid-open: Э, Е and similar;
- rounded: О;
- narrow rounded: У, Ю;
- spread: И, Ы;
- tongue/teeth shapes for visible consonant families where needed;
- rest/closed-neutral.

Map phonemes into mouth shapes and adjust by neighbouring sounds. Russian coarticulation means the mouth begins preparing for the next sound before the current sound ends. Do not animate each letter as a discrete pose.

Automatic lip-sync tools may provide a starting point, but Russian accuracy must be tested. Review the result manually against the waveform and the actual performance. Rhubarb Lip Sync and Papagayo-NG are candidates for testing, not guaranteed Russian solutions.

## 6. Performance-led lip sync

The voice track is the timing reference. Once the dialogue take is approved:
1. lock the final audio;
2. create or review a transcript;
3. align dialogue phrases and pauses;
4. generate a first mouth-shape pass;
5. correct stressed syllables, plosives, visible consonants and long vowels;
6. preserve mouth closure on М, Б and П where visually clear;
7. add jaw and cheek movement where useful;
8. watch the scene without sound and check whether the acting remains readable;
9. listen without looking and check that the voice performance carries the emotion.

Lip sync is not just mouth opening and closing. Eye direction, brows, head movement and listener reactions must support the same emotional beat.

## 7. Storyboard and shot design

Every scene should have a shot plan. For each shot record:
- shot ID and duration;
- framing: wide, medium, close-up, insert or over-the-shoulder;
- camera position and movement;
- character position and screen direction;
- who speaks and who listens;
- key pose at the beginning and end;
- facial expression and eye target;
- gesture or physical action;
- mouth-sync requirement;
- pause or reaction hold;
- sound cue, if any;
- transition and continuity notes.

Use wide shots to establish space, medium shots for interaction, close-ups for emotional turns and reaction shots for comedy. Do not cut randomly just to create movement.

## 8. Comic staging and editing

- Show the setup clearly before the punchline.
- Give the audience a clean view of the visual contradiction.
- Hold a reaction when it improves the laugh.
- Cut away before a character explains an obvious joke.
- Use silence deliberately.
- Maintain screen direction and eyelines across cuts.
- Avoid cutting on every sentence. Let a shot breathe when the acting is good.
- Use inserts for meaningful props, not decorative filler.
- A static shot is acceptable when the pose and timing are strong.

## 9. Animation economy

Spend animation effort where it is visible and valuable:
1. face and eye acting;
2. readable body pose;
3. timing and holds;
4. hand and prop interaction;
5. camera movement;
6. background movement only when motivated.

Do not animate every character continuously. A listening character may be still, with one eye movement or a small reaction. Avoid idle loops that distract from dialogue.

## 10. Black-and-white continuity

Before approving a scene, compare:
- line thickness across characters and backgrounds;
- shadow direction and density;
- face proportions;
- eye and mouth placement;
- grayscale separation;
- prop design;
- background detail;
- exposure and export consistency.

If a character changes shape between shots, fix the model or rig rather than hiding it with faster cuts.

## 11. Pilot scene test

Before building a full episode pipeline, produce one 30 to 60 second scene containing:
- two or more characters;
- Russian dialogue;
- one English phrase if the story requires it;
- one close-up reaction;
- one prop interaction;
- one comic pause;
- several mouth shapes;
- a simple camera cut;
- a final visual payoff.

The pilot passes only when the characters remain on-model, the dialogue is intelligible, mouth sync is credible, reaction timing works and the scene can be revised without rebuilding everything.

## 12. What not to do

- Do not copy The Simpsons or another series' character designs, colour treatment, layouts or signature staging.
- Do not use automatic lip sync without checking Russian output.
- Do not animate every syllable with exaggerated mouth movement.
- Do not use constant camera movement to disguise weak staging.
- Do not over-detail backgrounds.
- Do not make every character move at once.
- Do not render a full episode before a short pilot scene proves the pipeline.

## 13. Existing-episode review and shot-level revision

When reviewing a finished cut, inspect the complete moving image and soundtrack. A storyboard, still frame or written description cannot establish the quality of timing, performance or audio.

Create a shot-level review log with:
- exact timecode or time range;
- shot purpose and story information;
- what is visibly or audibly happening;
- what is unclear, late, static, inconsistent or distracting;
- impact on comprehension, character or comedy;
- recommended change;
- priority and estimated effort;
- status: observed, proposed, revised or verified.

Use these principles:

- **Static is not automatically bad.** Keep a held shot when the audience needs time to read a face, absorb a reveal or anticipate a response. Change it only when the hold loses intention or the performance becomes inert.
- **Animate the thought, not just the body.** A glance, blink, brow shift, breath, head angle or delayed response can communicate a character's internal change more economically than continuous motion.
- **Give reactions their own timing.** Do not cut away before the listener's reaction lands. Equally, do not hold after the joke has already resolved.
- **Use motivated camera changes.** A close-up should reveal a change in thought, emotion or information. Do not zoom or cut simply to disguise limited animation.
- **Keep the gag readable.** Establish the visual setup, direct the viewer's eye to the relevant object or gesture, then allow the payoff to register.
- **Check at phone size.** Text, diagrams, props, silhouettes and facial expressions must remain legible in the intended vertical or mobile format.
- **Protect the final beat.** Do not let an end card, logo or transition steal the reaction or punchline. The ending graphic should begin after the story's final beat has landed.
- **Use precise timing notes.** Write the intended action and hold in frames or timecode when known. Do not invent exact timings before inspecting the source clip.

For a revision, preserve the original render and project. Make changes in a new version, render a low-resolution comparison first, and verify every correction against the review log.

## 14. Vertical composition and reference comedy lessons

A previously inspected vertical animated comedy reference used character conflict, escalating awkward questions, status reversals and a strong contrast between exaggerated and composed behaviour. Its close-up sceptical expressions and changing reactions helped land punchlines. Apply the underlying craft selectively to JO without copying its specific scenes or character designs.

For JO vertical 9:16 shots:

- Design the staging for the full portrait frame from the start. Do not simply place a landscape scene in the centre of a portrait canvas.
- Use the vertical space for purposeful character scale, foreground/background depth, entrances, props, gestures and reaction framing.
- Avoid large unused black bands above and below a narrow central action strip unless the negative space is a deliberate visual device.
- Keep faces, hands, props and captions within safe viewing areas. Check the actual phone-size preview.
- Make captions readable without covering eyes, mouths or important gestures.
- Use close-ups for a meaningful change in thought, scepticism or emotional response. Use two-shots when the relationship or status contrast is the joke.
- Let the listener's silent reaction complete the exchange where it adds comic value.

A comic exchange should normally make its premise legible, escalate the awkwardness or conflict, then deliver a payoff or status reversal. Vary the pattern; avoid formulaic escalation in every scene.

