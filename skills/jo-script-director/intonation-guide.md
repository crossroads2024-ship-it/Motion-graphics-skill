# Intonation and Prosody Guide

This guide describes the intended human performance and practical ways to approximate it with limited TTS. Contour labels are production shorthand, not a substitute for listening to a native speaker.

## Contour notation

- **Rising ↗:** pitch moves upward towards the end or on the focused element.
- **Falling ↘:** pitch moves downward towards the end.
- **Level →:** pitch is sustained or relatively even. Use sparingly.
- **Fall-rise ↘↗:** pitch falls, then rises. Often signals reservation, contrast, uncertainty, politeness, or continuation.
- **Rise-fall ↗↘:** pitch rises and then falls. Can signal strong emotion, emphasis, surprise, or insistence.
- **Mixed:** describe movement across the phrase, such as a small rise on a name followed by a fall on the main clause.

## Russian: practical defaults

Russian is not English with different words. Use these as broad guidance and check naturalness with a fluent Russian speaker when precision matters.

- Neutral complete statements commonly end with a fall.
- Neutral information questions often have a prominent pitch movement on the focused word and a falling phrase ending.
- Yes/no questions may rise, but the rise can be concentrated on the focused word rather than applied mechanically to the final syllable.
- Contrastive focus can create a sharp pitch accent.
- Surprise, disbelief, insistence, politeness, and unfinished speech change the contour.
- Avoid flattening Russian dialogue into monotone.

## Example: «Мам, а я казах?»

**Искренний вопрос ребёнка**
- Намерение: ребёнок действительно хочет понять.
- Интонация: мягкое движение тона к смысловому фокусу «казах»; завершение определяется контекстом, а не механическим правилом.
- Эмоция: любопытство, лёгкая неуверенность.
- Фокус: «казах».
- Базовый подход к TTS: использовать вопросительную интонацию, если движок её поддерживает; сохранить естественный темп и мягкую громкость. Знак вопроса сам по себе не гарантирует нужного движения тона.

**Недоверие**
- Намерение: ребёнок проверяет неожиданную информацию.
- Интонация: более выраженное движение тона на смысловом фокусе.
- Подход к TTS: немного изменить параметры только в пределах реальных возможностей движка; проверить результат на слух.

**Вызов**
- Намерение: ребёнок возражает.
- Интонация: твёрдое завершение или контур с подъёмом и падением.
- Подход к TTS: выбирать темп, высоту и пунктуацию по возможностям конкретного движка. Не полагаться на пунктуацию как на автоматическое управление интонацией.

## Practical TTS control ladder

Use the least complex option that works:

1. **Line-level controls:** speed, pitch, volume. Record exact settings or relative values against the character's normal preset.
2. **Punctuation and wording:** use ordinary commas, full stops, question marks, ellipses, and sentence splitting. Use sparingly. Rewriting for natural focus is often better than adding punctuation.
3. **Phrase segmentation:** split at a natural syntactic or breath boundary, not automatically before the target word. Give chunks IDs such as L014-A and L014-B. Generate separately and assemble in order.
4. **Post-production:** if the editor offers pitch adjustment on a selected region, use a subtle change on the target phrase. A volume envelope changes loudness, not pitch. Check for metallic or unnatural sound.
5. **Human recording:** reserve for a line where exact emotional or word-level intonation is essential and the automated result is not convincing.

## Segmentation rules

- Do not split every sentence. Reserve this for story-critical lines.
- Prefer meaningful chunks, normally a short phrase rather than one isolated word.
- Preserve the original complete line in the script and retain the same dialogue ID.
- Add segment IDs, exact segment text, order, intended setting, and assembly note.
- Avoid cutting through a word or consonant-vowel transition.
- Use a small natural pause or a subtle crossfade only when it sounds right.
- Compare the assembled line with a single-pass version. Keep the more natural take.
- If the seam is audible, use a longer segment or revert to one pass.

## Stress and focus

- Mark one primary focus word per short line unless meaning requires more.
- Stress is not shouting.
- Use contrastive stress only when there is a real contrast.
- For Russian, mark lexical stress only when pronunciation guidance is needed or the word is ambiguous. Do not confuse lexical stress with sentence focus.

## Punctuation is not pitch automation

Punctuation can influence phrasing and pauses. It cannot reliably place a pitch rise on one selected word. Never promise that a comma, capital letters, ellipses, or an exclamation mark will create a precise contour.
