#!/usr/bin/env python3
"""JO Voice Finisher: local, free phrase-level audio finishing with FFmpeg."""
from __future__ import annotations

import json
import math
import os
import shutil
import subprocess
import tempfile
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

APP_NAME = "JO Voice Finisher"
AUDIO_TYPES = [("Audio files", "*.wav *.mp3 *.m4a *.aac *.ogg *.flac *.wma"), ("All files", "*.*")]
SAMPLE_RATE = 48000


def run_capture(args):
    return subprocess.run(args, capture_output=True, text=True, check=True)


def probe_duration(path: str) -> float:
    result = run_capture([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ])
    return float(result.stdout.strip())


class VoiceFinisher(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("1040x690")
        self.minsize(900, 600)
        self.rows = []
        self.selected = None
        self._build()
        self._check_tools()

    def _build(self):
        outer = ttk.Frame(self, padding=12)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="JO VOICE FINISHER", font=("Segoe UI", 18, "bold")).pack(anchor="w")
        ttk.Label(outer, text="Arrange generated phrase clips. Adjust each clip, preview it, then export one finished line.",
                  foreground="#555").pack(anchor="w", pady=(0, 10))

        toolbar = ttk.Frame(outer)
        toolbar.pack(fill="x", pady=(0, 8))
        ttk.Button(toolbar, text="Add audio clip", command=self.add_clip).pack(side="left")
        ttk.Button(toolbar, text="Add same file as another segment", command=self.add_same_file).pack(side="left", padx=6)
        ttk.Button(toolbar, text="Remove selected", command=self.remove_selected).pack(side="left")
        ttk.Button(toolbar, text="Move up", command=lambda: self.move(-1)).pack(side="left", padx=(14, 3))
        ttk.Button(toolbar, text="Move down", command=lambda: self.move(1)).pack(side="left")

        body = ttk.Panedwindow(outer, orient="horizontal")
        body.pack(fill="both", expand=True)
        left = ttk.Frame(body, padding=(0, 0, 10, 0))
        right = ttk.Frame(body, padding=(10, 0, 0, 0))
        body.add(left, weight=3)
        body.add(right, weight=2)

        ttk.Label(left, text="SEGMENTS IN PLAYBACK ORDER", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.listbox = tk.Listbox(left, height=18, activestyle="dotbox", font=("Segoe UI", 10))
        self.listbox.pack(fill="both", expand=True, pady=6)
        self.listbox.bind("<<ListboxSelect>>", self.on_select)
        ttk.Label(left, text="Tip: add the same source file twice and set different start/end times to split one recording into phrases.",
                  wraplength=440, foreground="#555").pack(anchor="w")

        ttk.Label(right, text="SELECTED SEGMENT SETTINGS", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.file_label = ttk.Label(right, text="No segment selected", wraplength=440)
        self.file_label.pack(anchor="w", pady=(8, 12))

        self.vars = {}
        fields = [
            ("start", "Start time (seconds)", "0"),
            ("end", "End time (seconds)", ""),
            ("speed", "Speed (%)", "100"),
            ("pitch", "Pitch shift (semitones)", "0"),
            ("volume", "Volume (dB)", "0"),
            ("gap", "Silence after clip (ms)", "100"),
        ]
        for key, label, default in fields:
            line = ttk.Frame(right)
            line.pack(fill="x", pady=4)
            ttk.Label(line, text=label, width=25).pack(side="left")
            var = tk.StringVar(value=default)
            self.vars[key] = var
            ttk.Entry(line, textvariable=var, width=12).pack(side="left")
        ttk.Label(right, text="Pitch uses FFmpeg's Rubber Band filter when available. Otherwise a basic resampling method is used, which can alter voice timbre.",
                  wraplength=440, foreground="#555").pack(anchor="w", pady=(8, 10))
        buttons = ttk.Frame(right)
        buttons.pack(fill="x", pady=4)
        ttk.Button(buttons, text="Apply settings", command=self.apply_settings).pack(side="left")
        ttk.Button(buttons, text="Preview selected", command=self.preview_selected).pack(side="left", padx=6)
        ttk.Separator(right).pack(fill="x", pady=14)
        ttk.Label(right, text="EXPORT", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        ttk.Label(right, text="Choose WAV for editing or MP3 for a smaller delivery file.",
                  foreground="#555").pack(anchor="w", pady=(4, 8))
        ttk.Button(right, text="Export finished dialogue…", command=self.export).pack(anchor="w")
        self.status = tk.StringVar(value="Checking FFmpeg…")
        ttk.Label(outer, textvariable=self.status, relief="sunken", anchor="w").pack(fill="x", pady=(10, 0))

    def _check_tools(self):
        missing = [x for x in ("ffmpeg", "ffprobe") if shutil.which(x) is None]
        if missing:
            self.status.set("Missing: " + ", ".join(missing) + ". Install FFmpeg and add it to PATH.")
        else:
            self.status.set("Ready. Processing stays on this computer; no audio is uploaded.")

    def add_clip(self):
        path = filedialog.askopenfilename(filetypes=AUDIO_TYPES)
        if not path:
            return
        try:
            duration = probe_duration(path)
        except Exception as exc:
            messagebox.showerror("Could not read audio", str(exc))
            return
        row = {"path": path, "start": 0.0, "end": duration, "speed": 100.0,
               "pitch": 0.0, "volume": 0.0, "gap": 100.0}
        self.rows.append(row)
        self.refresh()
        self.listbox.selection_clear(0, "end")
        self.listbox.selection_set(len(self.rows)-1)
        self.on_select()

    def add_same_file(self):
        idx = self.current_index()
        if idx is None:
            messagebox.showinfo("Select a segment", "Select a segment first.")
            return
        source = self.rows[idx]["path"]
        try:
            duration = probe_duration(source)
        except Exception as exc:
            messagebox.showerror("Could not read audio", str(exc))
            return
        row = {"path": source, "start": 0.0, "end": duration, "speed": 100.0,
               "pitch": 0.0, "volume": 0.0, "gap": 100.0}
        self.rows.insert(idx + 1, row)
        self.refresh()
        self.listbox.selection_set(idx + 1)
        self.on_select()

    def current_index(self):
        selection = self.listbox.curselection()
        return selection[0] if selection else None

    def refresh(self):
        self.listbox.delete(0, "end")
        for i, row in enumerate(self.rows):
            name = Path(row["path"]).name
            self.listbox.insert("end", f"{i+1:02d}. {name}  [{row['start']:.2f}s–{row['end']:.2f}s]  "
                                       f"speed {row['speed']:.0f}%  pitch {row['pitch']:+.1f} st")

    def on_select(self, _event=None):
        idx = self.current_index()
        if idx is None:
            return
        self.selected = idx
        row = self.rows[idx]
        self.file_label.config(text=Path(row["path"]).name)
        for key in self.vars:
            self.vars[key].set(str(row[key]))

    def apply_settings(self):
        idx = self.current_index()
        if idx is None:
            return False
        try:
            vals = {k: float(v.get()) for k, v in self.vars.items()}
            row = self.rows[idx]
            duration = probe_duration(row["path"])
            if vals["start"] < 0 or vals["end"] <= vals["start"] or vals["end"] > duration + 0.02:
                raise ValueError(f"Trim must be within 0 and {duration:.2f} seconds, with end after start.")
            if not 50 <= vals["speed"] <= 150:
                raise ValueError("Speed must be between 50% and 150%.")
            if not -6 <= vals["pitch"] <= 6:
                raise ValueError("Pitch must be between -6 and +6 semitones.")
            if not -24 <= vals["volume"] <= 12:
                raise ValueError("Volume must be between -24 and +12 dB.")
            if not 0 <= vals["gap"] <= 3000:
                raise ValueError("Gap must be between 0 and 3000 milliseconds.")
            row.update(vals)
            self.refresh()
            self.listbox.selection_set(idx)
            self.status.set("Settings applied.")
            return True
        except Exception as exc:
            messagebox.showerror("Check settings", str(exc))
            return False

    def remove_selected(self):
        idx = self.current_index()
        if idx is None:
            return
        self.rows.pop(idx)
        self.refresh()
        if self.rows:
            new_idx = min(idx, len(self.rows)-1)
            self.listbox.selection_set(new_idx)
            self.on_select()

    def move(self, delta):
        idx = self.current_index()
        if idx is None:
            return
        target = idx + delta
        if not 0 <= target < len(self.rows):
            return
        self.rows[idx], self.rows[target] = self.rows[target], self.rows[idx]
        self.refresh()
        self.listbox.selection_set(target)
        self.on_select()

    def filter_for(self, row):
        filters = [f"atrim=start={row['start']}:end={row['end']}", "asetpts=PTS-STARTPTS"]
        pitch_factor = 2 ** (row["pitch"] / 12.0)
        if abs(row["pitch"]) > 0.001:
            # Rubber Band performs independent pitch/time processing when compiled in.
            if self._has_rubberband():
                filters.append(f"rubberband=pitch={pitch_factor:.8f}:tempo=1")
            else:
                # Resample changes pitch and duration; atempo compensates duration.
                filters.extend([f"asetrate={int(round(SAMPLE_RATE * pitch_factor))}",
                                f"aresample={SAMPLE_RATE}",
                                f"atempo={1.0/pitch_factor:.8f}"])
        filters.append(f"atempo={row['speed']/100.0:.8f}")
        filters.append(f"volume={row['volume']:.3f}dB")
        filters.extend([f"aresample={SAMPLE_RATE}", "aformat=sample_fmts=s16:channel_layouts=stereo"])
        return ",".join(filters)

    def _has_rubberband(self):
        try:
            out = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True)
            return "rubberband" in (out.stdout + out.stderr)
        except Exception:
            return False

    def _render_segment(self, row, output):
        run_capture(["ffmpeg", "-y", "-v", "error", "-i", row["path"], "-vn",
                     "-af", self.filter_for(row), "-ar", str(SAMPLE_RATE), "-ac", "2",
                     "-c:a", "pcm_s16le", output])

    def preview_selected(self):
        idx = self.current_index()
        if idx is None:
            return
        if not self.apply_settings():
            return
        row = self.rows[idx]
        if shutil.which("ffplay") is None:
            messagebox.showinfo("Preview unavailable", "FFplay is not installed with your FFmpeg build. Export the clip and listen in your normal audio player.")
            return
        def worker():
            try:
                with tempfile.TemporaryDirectory() as tmp:
                    wav = os.path.join(tmp, "preview.wav")
                    self._render_segment(row, wav)
                    subprocess.run(["ffplay", "-nodisp", "-autoexit", "-loglevel", "error", wav],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                self.after(0, lambda: self.status.set("Preview finished."))
            except Exception as exc:
                self.after(0, lambda: messagebox.showerror("Preview failed", str(exc)))
        threading.Thread(target=worker, daemon=True).start()
        self.status.set("Rendering preview…")

    def export(self):
        if not self.rows:
            messagebox.showinfo("No audio", "Add at least one audio segment.")
            return
        if not self.apply_settings():
            return
        target = filedialog.asksaveasfilename(defaultextension=".wav",
                    filetypes=[("WAV audio", "*.wav"), ("MP3 audio", "*.mp3")],
                    initialfile="jo-dialogue-finished.wav")
        if not target:
            return
        rows = [dict(x) for x in self.rows]
        def worker():
            try:
                with tempfile.TemporaryDirectory() as tmp:
                    rendered = []
                    for i, row in enumerate(rows):
                        wav = os.path.join(tmp, f"segment_{i:03d}.wav")
                        self._render_segment(row, wav)
                        rendered.append(wav)
                        gap = row["gap"] / 1000.0
                        if gap > 0 and i < len(rows)-1:
                            silence = os.path.join(tmp, f"silence_{i:03d}.wav")
                            run_capture(["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
                                         "-i", f"anullsrc=r={SAMPLE_RATE}:cl=stereo",
                                         "-t", f"{gap:.3f}", "-c:a", "pcm_s16le", silence])
                            rendered.append(silence)
                    concat_file = os.path.join(tmp, "concat.txt")
                    with open(concat_file, "w", encoding="utf-8") as f:
                        for item in rendered:
                            safe = Path(item).as_posix().replace(chr(39), chr(92) + chr(39))
                            f.write("file '" + safe + "'\n")
                    if target.lower().endswith(".mp3"):
                        args = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                                "-i", concat_file, "-c:a", "libmp3lame", "-q:a", "2", target]
                    else:
                        args = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                                "-i", concat_file, "-c:a", "pcm_s16le", target]
                    run_capture(args)
                self.after(0, lambda: self.status.set("Export complete: " + target))
                self.after(0, lambda: messagebox.showinfo("Export complete", "Finished dialogue saved to:\n" + target))
            except Exception as exc:
                self.after(0, lambda: self.status.set("Export failed."))
                self.after(0, lambda: messagebox.showerror("Export failed", str(exc)))
        self.status.set("Exporting…")
        threading.Thread(target=worker, daemon=True).start()


if __name__ == "__main__":
    VoiceFinisher().mainloop()
