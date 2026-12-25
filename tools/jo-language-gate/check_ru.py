"""JO Russian-only gate. Python standard library only.

Usage:
  python check_ru.py FOLDER              run stages A to G, write FOLDER/qa-report.md
  python check_ru.py FOLDER --sign B --by NAME   record a manual review of stage B

Exit code: 0 all PASS, 1 a stage FAILED, 2 HOLD (a manual review is missing or out of date).
The scan finds wrong letters and changed words. It cannot judge grammar, spot every foreign word
written in Cyrillic, or read text drawn inside pictures or heard in audio: people must do that.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

RUSSIAN = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
KAZAKH = set("әғқңөұүһі")

# letter, name, files read, file compared with the approved script, what the human must confirm
STAGES = [
    ("A", "Script", ["script.md"], None,
     "grammar, idiom, natural speech, character voice, comedy; script approved by the owner"),
    ("B", "Storyboard", ["visible_text.txt"], None,
     "every sign, label, poster, prop, phone screen and interface in the storyboard is listed and is Russian"),
    ("C", "Animatic", ["animatic.md"], "animatic.md",
     "the animatic was watched; nothing added, cut or reworded"),
    ("D", "Voice", ["voice.md"], "voice.md",
     "every recording was listened to; only approved words are spoken, no extra words or foreign speech"),
    ("E", "Animation", ["visible_text.txt"], None,
     "every rendered scene, background, prop and screen was looked at; no other text appears"),
    ("F", "Editing", ["subtitles.srt", "titles.txt"], "subtitles.srt",
     "title cards, captions, credits and graphics were read on screen"),
    ("G", "Final export", ["script.md", "visible_text.txt", "subtitles.srt", "titles.txt"], "subtitles.srt",
     "the exported video was watched and heard in full, including music, laughter and background voices"),
]


def bad_words(text):
    """(line number, word, reason) for every word holding a letter outside the Russian alphabet."""
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        for word in re.findall(r"[^\W\d_]+", unicodedata.normalize("NFC", line)):
            letters = set(word.lower().replace("\u0301", ""))
            if letters <= RUSSIAN:
                continue
            if letters & KAZAKH:
                reason = "Kazakh letters"
            elif any("LATIN" in unicodedata.name(c, "") for c in word):
                reason = "Latin letters" if not letters & RUSSIAN else "Latin letters mixed into a Russian word"
            else:
                reason = "letters outside the Russian alphabet"
            found.append((number, word, reason))
    return found


def spoken(text):
    """Dialogue only, from lines such as **Диас:** words  or  Диас: words. Directions are ignored."""
    out = []
    for line in text.splitlines():
        match = re.match(r"^\s*\*\*[^*]+?:\*\*\s*(.*)$", line) \
            or re.match(r"^\s*\*\*[^*]+\*\*\s*\*\([^)]*\)\*\s*:\s*(.*)$", line) \
            or re.match(r"^\s*[^\s:#|*>-][^:|]{0,30}:\s+(.*)$", line)
        if match and match[1].strip():
            out.append(match[1].strip())
    return out


def stray_lines(text):
    """Line numbers that are neither dialogue, heading nor direction. Nothing may go unread."""
    return [n for n, line in enumerate(text.splitlines(), 1)
            if line.strip() and not spoken(line) and not re.match(r"^\s*(#.*|\*\(.*\)\*|\(.*\)|\[.*\]|-{3,})\s*$", line)]


def subtitle_text(text):
    keep = [l for l in text.splitlines() if l.strip() and not l.strip().isdigit() and "-->" not in l]
    return re.sub(r"<[^>]+>|\{[^}]*\}", "", "\n".join(keep))


def words(text):
    return re.findall(r"\w+", text.lower().replace("ё", "е").replace("\u0301", ""))


def difference(approved, other):
    """First place where the two word lists differ, or None."""
    if approved == other:
        return None
    i = next((i for i, (a, b) in enumerate(zip(approved, other)) if a != b), min(len(approved), len(other)))
    return (f"word {i + 1}: approved «{' '.join(approved[i:i + 5]) or '(end)'}», "
            f"found «{' '.join(other[i:i + 5]) or '(end)'}»")


def fingerprint(folder, files):
    digest = hashlib.sha256()
    for name in sorted(set(files) | {"script.md"}):   # a script change voids every sign-off
        path = folder / name
        digest.update(name.encode() + (path.read_bytes() if path.exists() else b"missing"))
    return digest.hexdigest()[:16]


def read(folder, name, problems):
    path = folder / name
    if not path.is_file():
        problems.append(f"{name} is missing")
        return ""
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        problems.append(f"{name} is not UTF-8")
        return ""
    if not text.strip():
        problems.append(f"{name} is empty (write «нет» if there is truly no text)")
    return text


def check(folder, stage):
    """Automatic problems for one stage."""
    _, _, files, compare, _ = stage
    problems, texts = [], {}
    for name in files:
        raw = texts[name] = read(folder, name, problems)
        if name.endswith(".srt"):
            shown = subtitle_text(raw)
        elif name in ("script.md", "animatic.md", "voice.md"):
            shown = "\n".join(spoken(raw))
            if raw.strip() and not shown:
                problems.append(f"{name} has no dialogue lines in the form «Имя: реплика»")
            problems += [f"{name}: line {n} is not dialogue, a heading or a direction in brackets"
                         for n in stray_lines(raw)]
        else:
            shown = raw
        problems += [f"{name}: «{w}» ({why}), text line {n}" for n, w, why in bad_words(shown)]
    if compare and texts.get(compare):
        approved = words(" ".join(spoken(read(folder, "script.md", problems))))
        found = subtitle_text(texts[compare]) if compare.endswith(".srt") else " ".join(spoken(texts[compare]))
        diff = difference(approved, words(found))
        if diff:
            problems.append(f"{compare} differs from the approved script at {diff}")
    return list(dict.fromkeys(problems))


def signoffs(folder):
    path = folder / "signoffs.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def run(folder):
    """[(letter, name, status, details)]. A stage after one that did not pass is BLOCKED."""
    results, blocked, signed = [], False, signoffs(folder)
    for stage in STAGES:
        letter, name, files, _, confirm = stage
        problems = check(folder, stage)
        record = signed.get(letter)
        if problems:
            status, details = "FAIL", problems
        elif blocked:
            status, details = "BLOCKED", ["an earlier stage has not passed"]
        elif not record:
            status, details = "HOLD", [f"manual review needed: {confirm}"]
        elif record.get("files") != fingerprint(folder, files):
            status, details = "HOLD", [f"files changed after the review, check again: {confirm}"]
        else:
            status, details = "PASS", [f"reviewed by {record['by']} on {record['date']}: {confirm}"]
        blocked = blocked or status != "PASS"
        results.append((letter, name, status, details))
    return results


def sign(folder, letter, by):
    """Record a manual review. Refused while the stage or an earlier one has not passed."""
    for stage, (l, _, status, details) in zip(STAGES, run(folder)):
        if l == letter:
            if status == "PASS":
                return
            if status != "HOLD":
                raise SystemExit(f"cannot sign stage {letter}: {status}: {'; '.join(details)}")
            data = signoffs(folder)
            data[letter] = {"by": by, "date": datetime.date.today().isoformat(), "files": fingerprint(folder, stage[2])}
            (folder / "signoffs.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            return
    raise SystemExit(f"unknown stage {letter}")


def report(folder, results):
    overall = "FAIL" if any(r[2] == "FAIL" for r in results) else \
        "PASS" if all(r[2] == "PASS" for r in results) else "HOLD"
    lines = [f"# Russian-only QA report: {folder.resolve().name}", "",
             f"Date: {datetime.date.today().isoformat()}. **Result: {overall}**", "",
             "| Stage | Name | Status |", "|---|---|---|"]
    lines += [f"| {l} | {n} | {s} |" for l, n, s, _ in results]
    for letter, name, status, details in results:
        lines += ["", f"## {letter}. {name}: {status}", ""] + [f"- {d}" for d in details]
    lines += ["", "## What the scan cannot do", "",
              "- Judge grammar, idiom or whether speech sounds natural.",
              "- Catch a foreign word written in Cyrillic letters, or Kazakh words without Kazakh letters.",
              "- Read text drawn inside pictures, or hear speech and lyrics in audio.", ""]
    (folder / "qa-report.md").write_text("\n".join(lines), encoding="utf-8")
    return overall


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--sign", choices=[s[0] for s in STAGES])
    parser.add_argument("--by")
    args = parser.parse_args()
    if not args.folder.is_dir():
        raise SystemExit(f"no such folder: {args.folder}")
    if args.sign:
        if not args.by:
            raise SystemExit("--by NAME is required: a person must own the review")
        sign(args.folder, args.sign, args.by)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    results = run(args.folder)
    overall = report(args.folder, results)
    for letter, name, status, details in results:
        print(f"{status:8}{letter}. {name}")
        if status in ("FAIL", "HOLD"):
            for detail in details:
                print(f"          {detail}")
    print("RESULT:", overall)
    return {"PASS": 0, "FAIL": 1, "HOLD": 2}[overall]


if __name__ == "__main__":
    sys.exit(main())
