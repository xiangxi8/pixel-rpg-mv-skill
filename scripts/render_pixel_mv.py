"""
Fast CLI Renderer for Pixel RPG Storytelling Music Videos (1280x720 @ 24fps).

Supports both:
  - Built-in royalty-free 8-bit Y2K pop ballad synthesis (zero copyright risk)
  - Custom user song audio via `--audio path/to/song.mp3`
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from pixel_mv_audio import prepare_external_audio, synthesize_y2k_ballad
from pixel_rpg_engine import LH, LW, SCENE_MAP, render_pixel_mv_frame, resolve_cover


def validate_config(cfg: dict) -> None:
    """Fail fast with clear messages on malformed storyboards (typos + timeline gaps)."""
    if "scenes" not in cfg or not isinstance(cfg["scenes"], list) or not cfg["scenes"]:
        raise SystemExit("[pixel-rpg-mv] ERROR: storyboard has no `scenes` array.")
    scenes = cfg["scenes"]
    prev_end = None
    for i, sc in enumerate(scenes):
        for key in ("type", "start_s", "end_s"):
            if key not in sc:
                raise SystemExit(f"[pixel-rpg-mv] ERROR: scene #{i+1} missing `{key}`.")
        stype = sc["type"]
        if stype not in SCENE_MAP:
            known = ", ".join(sorted(SCENE_MAP))
            raise SystemExit(f"[pixel-rpg-mv] ERROR: scene #{i+1} has unknown type `{stype}`.\n  Known types: {known}")
        try:
            s0, s1 = float(sc["start_s"]), float(sc["end_s"])
        except (TypeError, ValueError):
            raise SystemExit(f"[pixel-rpg-mv] ERROR: scene #{i+1} start_s/end_s must be numbers.")
        if s1 <= s0:
            raise SystemExit(f"[pixel-rpg-mv] ERROR: scene #{i+1} end_s ({s1}) must be > start_s ({s0}).")
        if prev_end is not None:
            if s0 < prev_end - 0.05:
                raise SystemExit(f"[pixel-rpg-mv] ERROR: scene #{i+1} starts at {s0}s, overlapping previous end {prev_end}s.")
            if s0 > prev_end + 0.05:
                print(f"[pixel-rpg-mv] WARN: gap between scenes at {prev_end:.2f}s -> {s0:.2f}s", flush=True)
        prev_end = s1

    # Opening cover sanity + occlusion warning
    cover = cfg.get("cover")
    if isinstance(cover, dict) and cover.get("enabled", True) is not False:
        try:
            float(cover.get("duration_s", 3.2))
        except (TypeError, ValueError):
            raise SystemExit("[pixel-rpg-mv] ERROR: cover.duration_s must be a number.")


def save_contact_sheet(cfg: dict, fps: int, scale: int, out_path: str) -> None:
    """Scene-labeled contact sheet. Samples mid-scene (transition-safe) and stamps scene # + type."""
    import numpy as _np
    from PIL import ImageDraw, ImageFont

    xfade = float(cfg.get("xfade_s", 0.0) or 0.0)
    picks = []  # (thumb, label)
    # Opening cover first, sampled mid-card (before the fade-out window)
    cover = cfg.get("cover") or {}
    if isinstance(cover, dict) and cover.get("enabled", True) is not False:
        cdur = float(cover.get("duration_s", 0.0) or 0.0)
        if cdur > 0:
            fi = int(round(cdur * 0.45 * fps))
            thumb = Image.fromarray(render_pixel_mv_frame(cfg, fi, fps=fps, scale=scale)).resize((480, 270), Image.NEAREST)
            picks.append((thumb, "#0 cover_title"))
    for idx, sc in enumerate(cfg["scenes"]):
        s0, s1 = float(sc["start_s"]), float(sc["end_s"])
        span = s1 - s0
        type_name = sc.get("type", "?")
        # Sample after the crossfade has resolved, at ~62% of the scene.
        frac = min(0.92, max(0.62, (xfade + 0.1) / span if span > 0 else 0.62))
        times = [frac]
        if type_name == "save_slots_finale":
            times = [0.30, 0.80]  # show both save menu & firework finale
        for f in times:
            fi = int(round((s0 + span * f) * fps))
            thumb = Image.fromarray(render_pixel_mv_frame(cfg, fi, fps=fps, scale=scale)).resize((480, 270), Image.NEAREST)
            picks.append((thumb, f"#{idx+1} {type_name}"))

    cols = min(4, max(1, len(picks)))
    rows = (len(picks) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * 480, rows * 270), (16, 15, 22))
    for i, (im, label) in enumerate(picks):
        x, y = (i % cols) * 480, (i // cols) * 270
        canvas.paste(im, (x, y))
        # label chip
        try:
            font = ImageFont.truetype(str(Path(__file__).resolve().parent / "DejaVuSansMono.ttf"), 14)
        except Exception:
            font = ImageFont.load_default()
        dd = ImageDraw.Draw(canvas)
        tw = dd.textlength(label, font=font)
        dd.rectangle([x + 6, y + 6, x + 14 + tw, y + 26], fill=(16, 15, 22))
        dd.text((x + 10, y + 8), label, font=font, fill=(236, 192, 76))
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, quality=92)


def export_gif(mp4_path: str, gif_path: str, start_s: float = 12.0, dur_s: float = 6.5) -> None:
    Path(gif_path).parent.mkdir(parents=True, exist_ok=True)
    vf = (
        f"trim={start_s:.2f}:{start_s + dur_s:.2f},setpts=PTS-STARTPTS,fps=12,scale=480:-1:flags=neighbor,"
        "split[s0][s1];[s0]palettegen=max_colors=128:stats_mode=diff[p];"
        "[s1][p]paletteuse=dither=none"
    )
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp4_path, "-vf", vf, "-loop", "0", gif_path], check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Pixel RPG Storytelling MV (1280x720 @ 24fps)")
    parser.add_argument("--config", required=True, help="Path to MV storyboard JSON")
    parser.add_argument("--output", required=True, help="Output MP4 path")
    parser.add_argument("--audio", default="", help="Optional custom MP3/WAV song path (uses built-in 8-bit ballad if omitted)")
    parser.add_argument("--contact-sheet", default="", help="Optional contact sheet JPG path")
    parser.add_argument("--gif", default="", help="Optional README preview GIF path")
    parser.add_argument("--audio-preview", default="", help="Optional MP3 copy of audio for QA")
    parser.add_argument("--no-cover", action="store_true", help="Skip the opening cover / title card")
    parser.add_argument("--cover-seconds", type=float, default=None, help="Opening cover duration in seconds (default 3.2)")
    parser.add_argument("--cover-title", default="", help="Song title printed on the cover")
    parser.add_argument("--artist", default="", help="Artist name printed on the cover")
    args = parser.parse_args()

    t0 = time.time()
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    if args.no_cover or args.cover_seconds is not None or args.cover_title or args.artist:
        cv = cfg.get("cover")
        if not isinstance(cv, dict):
            cv = {}
        if args.no_cover:
            cv["enabled"] = False
        if args.cover_seconds is not None:
            cv["duration_s"] = max(0.0, float(args.cover_seconds))
        if args.cover_title:
            cv["main_title"] = args.cover_title
        if args.artist:
            cv["artist"] = args.artist
        cfg["cover"] = cv
    validate_config(cfg)
    # Default a gentle crossfade on hard cuts unless the board opts out (xfade_s = 0).
    cfg.setdefault("xfade_s", 0.30)
    fps = int(cfg.get("fps", 24))
    scale = int(cfg.get("scale", 4))
    w, h = LW * scale, LH * scale
    total_dur = max(float(sc["end_s"]) for sc in cfg["scenes"])
    n_frames = int(math.ceil(total_dur * fps))

    cover = resolve_cover(cfg, args.audio)
    cover_dur = float(cover.get("duration_s", 0.0) or 0.0)
    if cover.get("enabled", True) and cover_dur > 0:
        # Never let the card swallow the whole MV
        if cover_dur > total_dur - 0.5:
            cover_dur = max(0.8, min(cover_dur, total_dur * 0.5))
            cover["duration_s"] = cover_dur
            print(f"[pixel-rpg-mv] WARN: cover longer than the MV; clamped to {cover_dur:.1f}s.", flush=True)
        elif cover_dur > 6.0:
            print(f"[pixel-rpg-mv] WARN: cover.duration_s={cover_dur}s is long; 2.5-4s is typical.", flush=True)
        first = cfg["scenes"][0]
        s0, s1 = float(first["start_s"]), float(first["end_s"])
        hidden = cover_dur - s0
        if hidden > 0.05 and hidden > 0.6 * (s1 - s0):
            print(
                f"[pixel-rpg-mv] WARN: cover ({cover_dur:.1f}s) hides {hidden:.1f}s of scene #1 "
                f"({first.get('type')}, {s1 - s0:.1f}s long). Use --cover-seconds or --no-cover.",
                flush=True,
            )

    print(f"[pixel-rpg-mv] {cfg.get('title','MV')} | {w}x{h}@{fps}fps | {len(cfg['scenes'])} scenes | {total_dur:.2f}s ({n_frames} frames)", flush=True)
    if cover.get("enabled", True) and cover_dur > 0:
        print(
            f"  Cover card: 「{cover['title']}」 · {cover.get('artist') or '—'} "
            f"| {cover_dur:.1f}s"
            + (f" · {cover['subtitle']}" if cover.get("subtitle") else ""),
            flush=True,
        )
    else:
        print("  Cover card: off", flush=True)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    # ignore_cleanup_errors: on Windows ffmpeg can still hold the log file when the
    # temp dir is torn down, which used to mask the real render exception.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
        wav_path = str(Path(tmpdir) / "song.wav")
        ffmpeg_log = str(Path(tmpdir) / "ffmpeg.log")

        if args.audio:
            a_stats = prepare_external_audio(args.audio, total_dur, wav_path)
            print(f"  External audio prepared: RMS={a_stats['rms_db']} dBFS | Peak={a_stats['peak_db']} dBFS", flush=True)
        else:
            a_stats = synthesize_y2k_ballad(total_dur, wav_path, bpm=float(cfg.get("bpm", 88.0)))
            print(f"  8-bit Y2K ballad synthesized: RMS={a_stats['rms_db']} dBFS | Peak={a_stats['peak_db']} dBFS", flush=True)

        if args.audio_preview:
            Path(args.audio_preview).parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav_path, "-c:a", "libmp3lame", "-b:a", "192k", args.audio_preview], check=True)

        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "rawvideo", "-vcodec", "rawvideo", "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-",
            "-i", wav_path,
            "-c:v", "libx264", "-profile:v", "high", "-level:v", "4.1", "-pix_fmt", "yuv420p",
            "-crf", "16", "-preset", "medium",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
            args.output,
        ]
        with open(ffmpeg_log, "wb") as logf:
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=logf)
            assert proc.stdin is not None
            for fi in range(n_frames):
                rgb = render_pixel_mv_frame(cfg, fi, fps=fps, scale=scale)
                proc.stdin.write(rgb.tobytes())
                if (fi + 1) % 240 == 0 or (fi + 1) == n_frames:
                    print(f"  Rendered {fi+1}/{n_frames} frames ({time.time()-t0:.1f}s)", flush=True)
            proc.stdin.close()
            rc = proc.wait()
            if rc != 0:
                raise RuntimeError(f"FFmpeg error (rc={rc}): {Path(ffmpeg_log).read_text(errors='ignore')}")

    size_mb = Path(args.output).stat().st_size / (1024 * 1024)
    print(f"  MP4 encoded: {args.output} ({size_mb:.2f} MB)", flush=True)

    if args.contact_sheet:
        save_contact_sheet(cfg, fps, scale, args.contact_sheet)
        print(f"  Contact sheet saved: {args.contact_sheet}", flush=True)

    if args.gif:
        export_gif(args.output, args.gif, start_s=13.5, dur_s=7.0)
        gif_mb = Path(args.gif).stat().st_size / (1024 * 1024)
        print(f"  GIF saved: {args.gif} ({gif_mb:.2f} MB)", flush=True)

    print(f"[pixel-rpg-mv] Done in {time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
