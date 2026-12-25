# JO Russian-only Production Gates

Permanent for every episode, short, scene, trailer, promotional clip and spin-off. The language rule itself is in SKILL.md, "Russian-only production standard"; this file says how each stage proves it. It applies to JO only.

A stage is PASS, FAIL, HOLD (a person has not reviewed it, or the files changed afterwards) or BLOCKED (an earlier stage has not passed). Only PASS may move forward. A failed stage goes back for correction.

## Production folder

| File | Contents |
|---|---|
| `script.md` | the approved dialogue, one line each as `**Имя:** реплика`; only headings and bracketed directions besides |
| `visible_text.txt` | every readable text in the picture: signs, props, phone screens, messages, interfaces (`нет` if none) |
| `animatic.md` | dialogue as it stands in the animatic |
| `voice.md` | dialogue as actually recorded, written after listening |
| `subtitles.srt` | final subtitles or burned-in captions |
| `titles.txt` | opening and closing titles, credits, cover and promotional text |

```
python tools/jo-language-gate/check_ru.py FOLDER
python tools/jo-language-gate/check_ru.py FOLDER --sign A --by NAME
```

The first command writes `qa-report.md` in the folder; that is the final export QA report. A sign-off is a person stating they did the review. Claude may sign only a review it actually carried out, and never one that needs hearing.

## Story logic gate (stage A0, before script approval)

- [ ] A beat-by-beat cause-and-effect chain has been checked
- [ ] Chronology, dates, future plans and time jumps are consistent
- [ ] The initiator and responsible person for every call, message and important action are clear
- [ ] Character knowledge, beliefs and motivations are plausible at each beat
- [ ] Pronouns and references have clear referents
- [ ] Props, physical actions and stage directions agree with the dialogue
- [ ] Every reply follows from the preceding line or visible action
- [ ] A first-time viewer can follow the scene without unstated assumptions
- [ ] Any deliberate misunderstanding is distinguishable from an accidental continuity error
- Story logic status: PASS / REVISE / HOLD
- Internal review by / date:

A0 must be PASS before stage A can pass. A contradiction, unexplained change of plan, unclear action owner or missing causal link means REVISE. Do not proceed by guessing what the writer intended.

## Script approval (stage A)

- [ ] Every line and visible text is Russian
- [ ] Grammar, agreement, case, aspect and word order read through
- [ ] Idiom and pragmatics audit done
- [ ] Character voices and children's ages fit
- [ ] Comedy works without explaining a translation
- Internal review by / date:
- Native speaker review: none / name and date
- Owner approval: pending / approved on

## Storyboard text inspection (stage B)

- [ ] Signs, posters, labels and shop fronts
- [ ] Phone screens, notifications, caller names, keyboards, app buttons
- [ ] Computer and television screens
- [ ] Books, notes, boards, packaging, clothing prints, money
- [ ] Each item above is in `visible_text.txt`

## Voice compliance (stages C and D)

- [ ] Every take listened to and written into `voice.md` as heard
- [ ] No improvised words, fillers or foreign speech
- [ ] Background voices, laughter and song lyrics checked for foreign words

## Animation and editing compliance (stages E and F)

- [ ] New and reused artwork looked at for hidden lettering
- [ ] Generated pictures checked for invented or foreign lettering
- [ ] Captions, title cards, credits and watermarks read on screen
- [ ] Logo and end card checked

## Final export (stage G)

- [ ] Exported file watched and heard from start to end
- [ ] Cover, thumbnail, post caption and hashtags are in `titles.txt` and Russian
- [ ] `qa-report.md` says PASS
