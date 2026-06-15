#!/usr/bin/env python3
"""Deterministic semantic-noise recipes for the MMTB noise-robustness axis.

Each recipe applies one realistic degradation to a clean media file and emits
**deterministic** bytes (same input + same params -> same sha256), so the new
`-noise_{weak,strong}` task's media.toml `sha256` stays stable across rebuilds.

Design goals (see docs/noise-augmentation-playbook.md):
  * Realistic / semantic, not artificial white noise.
  * Resistant to trivial CLI removal — degradations are either information-
    destructive (band/detail loss, heavy compression) or signal-like overlays
    (real cough/wind/babble samples), which standard denoisers cannot separate.
  * Deterministic — no unseeded RNG; sample-overlay recipes take a fixed file.

Recipes:
  audio:
    faraway-speech   -- bandpass + level cut + room reverb ("recorded across
                        the room / through a wall"). Info-destructive: the lost
                        high/low bands cannot be recovered by EQ.
    overlay-sample   -- mix a real license-free noise sample (cough, wind,
                        babble, traffic, room-tone) at a target level. Loops/
                        trims the sample to cover the clip. Signal-like -> not
                        removable by spectral subtraction.
  video:
    resolution-drop  -- downscale then upscale (detail permanently lost).
    frame-rate-drop  -- reduce frame rate then restore timestamps (judder).
    bitrate-crush    -- re-encode at high CRF (blocking/banding artifacts).

Levels: pass --level weak|strong (maps to per-recipe param presets) OR set the
explicit numeric param to override. See docs for the weak/strong calibration.

Usage:
  uv run python scripts/noise_recipes.py resolution-drop \\
      --in clean.mp4 --out noised.mp4 --level strong
  uv run python scripts/noise_recipes.py faraway-speech \\
      --in clean.wav --out noised.wav --level weak
  uv run python scripts/noise_recipes.py overlay-sample \\
      --in clean.wav --out noised.wav --sample wind_cc0.wav --level strong
  uv run python scripts/noise_recipes.py <recipe> --help
"""
from __future__ import annotations

import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

# Per-recipe (weak, strong) presets. Override with the explicit numeric flag.
PRESETS = {
    "faraway-speech": {"weak": dict(hp=250, lp=4000, vol=0.6, echo=0.2),
                       "strong": dict(hp=400, lp=2600, vol=0.35, echo=0.4)},
    "overlay-sample": {"weak": dict(level=-18.0), "strong": dict(level=-8.0)},
    "resolution-drop": {"weak": dict(factor=2.0), "strong": dict(factor=4.0)},
    "frame-rate-drop": {"weak": dict(fps=15), "strong": dict(fps=6)},
    "bitrate-crush": {"weak": dict(crf=34), "strong": dict(crf=46)},
}


def _run(args: list[str], dry: bool) -> None:
    cmd = ["ffmpeg", "-y", "-nostdin", *args]
    if dry:
        print(" ".join(cmd))
        return
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-2000:] + "\n")
        raise SystemExit(f"ffmpeg failed ({r.returncode})")


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def _emit(out: Path, dry: bool) -> None:
    if not dry:
        print(f"wrote {out}  sha256={_sha256(out)}")


def _preset(recipe: str, level: str | None) -> dict:
    return dict(PRESETS[recipe][level]) if level else {}


# ---------------------------------------------------------------- audio
def faraway_speech(a) -> None:
    p = _preset("faraway-speech", a.level)
    hp = a.hp if a.hp is not None else p["hp"]
    lp = a.lp if a.lp is not None else p["lp"]
    vol = a.vol if a.vol is not None else p["vol"]
    echo = a.echo if a.echo is not None else p["echo"]
    # bandpass (irreversible band loss) -> volume cut -> short room reverb.
    af = (
        f"highpass=f={hp},lowpass=f={lp},volume={vol},"
        f"aecho=0.8:0.85:40|55:{echo}|{echo*0.7:.3f}"
    )
    _run(["-i", str(a.inp), "-af", af, "-ar", "44100", "-ac", "1", str(a.out)], a.dry)
    _emit(a.out, a.dry)


def overlay_sample(a) -> None:
    p = _preset("overlay-sample", a.level)
    level = a.level_db if a.level_db is not None else p["level"]
    # Loop the noise sample to cover the clip, set its level, mix; end with the
    # primary stream (-shortest via amix duration=first). Deterministic given
    # a fixed sample file.
    fc = (
        f"[1:a]aloop=loop=-1:size=2147483647,volume={level}dB[n];"
        f"[0:a][n]amix=inputs=2:duration=first:dropout_transition=0[a]"
    )
    _run([
        "-i", str(a.inp), "-i", str(a.sample),
        "-filter_complex", fc, "-map", "[a]",
        "-ar", "44100", "-ac", "1", str(a.out),
    ], a.dry)
    _emit(a.out, a.dry)


# ---------------------------------------------------------------- video
def resolution_drop(a) -> None:
    p = _preset("resolution-drop", a.level)
    f = a.factor if a.factor is not None else p["factor"]
    # Downscale by `f` then back up — detail is permanently lost (defeats
    # upscaling). Keep audio untouched.
    vf = f"scale=iw/{f}:ih/{f}:flags=bilinear,scale=iw*{f}:ih*{f}:flags=bilinear"
    _run(["-i", str(a.inp), "-vf", vf, "-c:a", "copy", str(a.out)], a.dry)
    _emit(a.out, a.dry)


def frame_rate_drop(a) -> None:
    p = _preset("frame-rate-drop", a.level)
    fps = a.fps if a.fps is not None else p["fps"]
    _run(["-i", str(a.inp), "-vf", f"fps={fps}", "-c:a", "copy", str(a.out)], a.dry)
    _emit(a.out, a.dry)


def bitrate_crush(a) -> None:
    p = _preset("bitrate-crush", a.level)
    crf = a.crf if a.crf is not None else p["crf"]
    _run([
        "-i", str(a.inp), "-c:v", "libx264", "-crf", str(crf),
        "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", str(a.out),
    ], a.dry)
    _emit(a.out, a.dry)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="recipe", required=True)

    def common(sp):
        sp.add_argument("--in", dest="inp", type=Path, required=True)
        sp.add_argument("--out", dest="out", type=Path, required=True)
        sp.add_argument("--level", choices=["weak", "strong"], help="preset severity")
        sp.add_argument("--dry", action="store_true", help="print ffmpeg cmd only")

    s = sub.add_parser("faraway-speech"); common(s)
    s.add_argument("--hp", type=int); s.add_argument("--lp", type=int)
    s.add_argument("--vol", type=float); s.add_argument("--echo", type=float)
    s.set_defaults(func=faraway_speech)

    s = sub.add_parser("overlay-sample"); common(s)
    s.add_argument("--sample", type=Path, required=True, help="license-free noise sample")
    s.add_argument("--level-db", type=float, help="overlay level in dB (override preset)")
    s.set_defaults(func=overlay_sample)

    s = sub.add_parser("resolution-drop"); common(s)
    s.add_argument("--factor", type=float)
    s.set_defaults(func=resolution_drop)

    s = sub.add_parser("frame-rate-drop"); common(s)
    s.add_argument("--fps", type=int)
    s.set_defaults(func=frame_rate_drop)

    s = sub.add_parser("bitrate-crush"); common(s)
    s.add_argument("--crf", type=int)
    s.set_defaults(func=bitrate_crush)

    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
