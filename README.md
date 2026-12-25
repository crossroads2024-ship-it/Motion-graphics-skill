<div align="center">

# Motion Video Director

**A Claude Code skill for motion graphics and video editing.**

Plan, animate, edit, caption and sound-design complete videos with Claude Code, Codex or Cursor. Everything renders locally, with no After Effects or Premiere.

</div>

## JO Studio production suite

This repository also contains a dedicated production workflow for JO, an original Russian-first black-and-white animated family sitcom. The JO workflow combines story development, sitcom comedy, idiomatic Russian dialogue, voice performance, 2D animation, storyboarding, lip sync, audio and release QA.

Start here:
- [JO Studio Director: master workflow](skills/jo-script-director/SKILL.md)
- [JO Series Bible](skills/jo-script-director/series-bible.md)
- [Comedy and Story Writing Guide](skills/jo-script-director/comedy-writing-guide.md)
- [Russian Dialogue Guide](skills/jo-script-director/russian-dialogue-guide.md)
- [Voice Performance and TTS Guide](skills/jo-script-director/voice-performance-guide.md)
- [Intonation and Prosody Guide](skills/jo-script-director/intonation-guide.md)
- [2D Animation and Storyboard Guide](skills/jo-script-director/animation-direction-guide.md)
- [Integrated Production Pipeline](skills/jo-script-director/production-pipeline.md)
- [Production Script Template](skills/jo-script-director/script-template.md)
- [Studio Quality Checklist](skills/jo-script-director/quality-checklist.md)
- [Low-Cost TTS Workarounds](skills/jo-script-director/tts-workarounds.md)
- [JO Voice Finisher](tools/jo-voice-finisher/README.md)

### JO tool and cost policy

The general Motion Video Director workflow contains optional and paid-provider integrations. They are not JO defaults. JO is local-first and must not require ElevenLabs credits or another paid voice subscription unless the user explicitly approves a change. Check model, voice and dataset licences separately before commercial use. The JO Voice Finisher edits generated audio; it does not generate voices.

For JO, tell your coding agent: **"Read skills/jo-script-director/SKILL.md and follow the complete JO Studio workflow. Continue from the current approved production stage."**

## General Motion Video Director

The general-purpose motion graphics and video editing skill remains separate. It covers code-drawn motion graphics, raw-footage editing, previews, rendering and sound design. Its provider-specific instructions apply only when that workflow is explicitly selected, not automatically to JO.

## Repository structure

- skills/motion-video-director/: general motion graphics and video editing.
- skills/jo-script-director/: JO's integrated story, dialogue, voice and animation production system.
- tools/jo-voice-finisher/: optional offline audio editing utility.
