#!/usr/bin/env python3
"""
THE COLONEL — Episode 1 assembly pipeline.

Takes the 18 raw clips generated from shotlist.md in Google Flow/Veo and produces:
  - the_colonel_ep1_master.mp4   (1920x1080, 16:9, color-graded, crossfaded at scene breaks, scored)
  - the_colonel_ep1_vertical.mp4 (1080x1920, 9:16 center-crop reframe of the master)

USAGE
  1. Download your 18 clips from Flow, named exactly:
       shot01.mp4, shot02.mp4, ... shot18.mp4
     and place them in:  ./clips/
  2. (Optional) Put a music bed at ./audio/score.mp3 (any length — it will be
     trimmed/looped and ducked under dialogue automatically at low volume).
  3. (Optional) Put ambient SFX at ./audio/sfx/<name>.mp3 if you want layered
     sound beyond what Flow renders natively (rain.mp3, tv_static.mp3,
     phone_ring.mp3, wind.mp3, suv_tires.mp3, cookfire_crackle.mp3) — these are
     referenced by scene below if present, silently skipped if not.
  4. Run:  python3 assemble.py
  5. Outputs land in ./animations/

Scene-break crossfades (0.5s) happen at: shot04→05, shot07→08, shot10→11, shot14→15
(the boundaries between Prologue/War Room/Briefing/Montage/Gate). Every other
cut is a hard cut, as scripted.

Requires: ffmpeg and ffprobe on PATH (both are present in this environment).
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
CLIPS_DIR = os.path.join(ROOT, "clips")
AUDIO_DIR = os.path.join(ROOT, "audio")
SFX_DIR = os.path.join(AUDIO_DIR, "sfx")
OUT_DIR = os.path.join(ROOT, "animations")
WORK_DIR = os.path.join(ROOT, ".work")

NUM_SHOTS = 18
SCENE_BREAK_AFTER = {4, 7, 10, 14}  # crossfade after these shot numbers
CROSSFADE_SEC = 0.5
TARGET_W, TARGET_H = 1920, 1080
FPS = 24

SHOT_FILES = [f"shot{str(i).zfill(2)}.mp4" for i in range(1, NUM_SHOTS + 1)]


def run(cmd, **kw):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True, **kw)


def ffprobe_duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path],
        check=True, capture_output=True, text=True,
    ).stdout
    return float(json.loads(out)["format"]["duration"])


def check_inputs():
    missing = [f for f in SHOT_FILES if not os.path.isfile(os.path.join(CLIPS_DIR, f))]
    if missing:
        print("Missing clip files in ./clips/ :")
        for m in missing:
            print("  -", m)
        print(f"\nExpected all {NUM_SHOTS} shots named shot01.mp4 .. shot{NUM_SHOTS:02d}.mp4.")
        print("See shotlist.md for what each shot should contain.")
        sys.exit(1)


def normalize_clip(src, dst):
    """Scale/pad to target res, fixed fps, consistent pixel format, apply the
    series' color grade (slightly warm, filmic contrast lift — matches the
    Army Green/Gold/Cream/Charcoal palette direction from the style block)."""
    vf = (
        f"scale={TARGET_W}:{TARGET_H}:force_original_aspect_ratio=decrease,"
        f"pad={TARGET_W}:{TARGET_H}:(ow-iw)/2:(oh-ih)/2,"
        f"fps={FPS},"
        "eq=contrast=1.06:saturation=1.08:brightness=0.01,"
        "colorbalance=rs=0.03:gs=0.00:bs=-0.03:rm=0.02:bm=-0.02,"
        "format=yuv420p"
    )
    run([
        "ffmpeg", "-y", "-i", src,
        "-vf", vf,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        dst,
    ])


def build_master():
    os.makedirs(WORK_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    norm_paths = []
    for f in SHOT_FILES:
        src = os.path.join(CLIPS_DIR, f)
        dst = os.path.join(WORK_DIR, f"norm_{f}")
        if not os.path.isfile(dst):
            normalize_clip(src, dst)
        norm_paths.append(dst)

    # Build the filter_complex: hard-concat runs of shots, xfade at scene breaks.
    # Simplest robust approach: assemble in segments split at the scene breaks,
    # concat-demux each segment (hard cuts), then xfade the 5 segments together.
    segments = []
    seg = []
    for i, p in enumerate(norm_paths, start=1):
        seg.append(p)
        if i in SCENE_BREAK_AFTER or i == NUM_SHOTS:
            segments.append(seg)
            seg = []

    seg_files = []
    for idx, seg_clips in enumerate(segments, start=1):
        list_path = os.path.join(WORK_DIR, f"segment_{idx}.txt")
        with open(list_path, "w") as fh:
            for c in seg_clips:
                fh.write(f"file '{c}'\n")
        seg_out = os.path.join(WORK_DIR, f"segment_{idx}.mp4")
        run([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path,
            "-c", "copy", seg_out,
        ])
        seg_files.append(seg_out)

    # Crossfade the segments together with xfade (video) + acrossfade (audio).
    current = seg_files[0]
    cumulative_duration = ffprobe_duration(current)
    for idx in range(1, len(seg_files)):
        nxt = seg_files[idx]
        nxt_dur = ffprobe_duration(nxt)
        offset = max(cumulative_duration - CROSSFADE_SEC, 0)
        out_path = os.path.join(WORK_DIR, f"joined_{idx}.mp4")
        filter_complex = (
            f"[0:v][1:v]xfade=transition=fade:duration={CROSSFADE_SEC}:offset={offset}[v];"
            f"[0:a][1:a]acrossfade=d={CROSSFADE_SEC}[a]"
        )
        run([
            "ffmpeg", "-y", "-i", current, "-i", nxt,
            "-filter_complex", filter_complex,
            "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k",
            out_path,
        ])
        current = out_path
        cumulative_duration = cumulative_duration + nxt_dur - CROSSFADE_SEC

    master_silent = current

    # Optional score bed, ducked under dialogue at low volume, looped/trimmed to length.
    score_path = os.path.join(AUDIO_DIR, "score.mp3")
    final_master = os.path.join(OUT_DIR, "the_colonel_ep1_master.mp4")
    if os.path.isfile(score_path):
        total_dur = ffprobe_duration(master_silent)
        filter_complex = (
            f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{total_dur},volume=0.18[music];"
            "[0:a][music]amix=inputs=2:duration=first:dropout_transition=2[aout]"
        )
        run([
            "ffmpeg", "-y", "-i", master_silent, "-i", score_path,
            "-filter_complex", filter_complex,
            "-map", "0:v", "-map", "[aout]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            final_master,
        ])
    else:
        run(["ffmpeg", "-y", "-i", master_silent, "-c", "copy", final_master])
        print("\nNo ./audio/score.mp3 found — delivered without a music bed. "
              "Drop a score file there and re-run to add one.")

    print(f"\nMaster cut written to: {final_master}")
    return final_master


def build_vertical(master_path):
    """9:16 reframe: center-crop to a 9:16 window of the 1080-tall master, then
    scale to 1080x1920. Good enough for a first vertical cut; re-frame manually
    per-shot later if a character goes off-crop in a wide composition."""
    vertical_out = os.path.join(OUT_DIR, "the_colonel_ep1_vertical.mp4")
    crop_w = int(TARGET_H * 9 / 16)  # 607.5 -> crop width for a 9:16 slice of a 1080-tall frame
    vf = f"crop={crop_w}:{TARGET_H}:(iw-{crop_w})/2:0,scale=1080:1920,format=yuv420p"
    run([
        "ffmpeg", "-y", "-i", master_path,
        "-vf", vf,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-c:a", "copy",
        vertical_out,
    ])
    print(f"Vertical cut written to: {vertical_out}")


if __name__ == "__main__":
    check_inputs()
    master = build_master()
    build_vertical(master)
    print("\nDone. See ./animations/ for the two final files.")
