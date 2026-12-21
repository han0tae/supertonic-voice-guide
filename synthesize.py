#!/usr/bin/env python3
"""Supertonic 3 + Voice Builder JSON starter.

Examples:
  # 1) Validate a Voice Builder export without downloading the model
  python synthesize.py --voice-json voices/my_voice.json --validate-only

  # 2) Synthesize with a custom voice
  python synthesize.py --voice-json voices/my_voice.json \
      --text "안녕하세요. 제 목소리로 만든 음성입니다." --lang ko -o output.wav

  # 3) No custom JSON yet: smoke-test with a built-in voice
  python synthesize.py --builtin M1 --text "안녕하세요." --lang ko -o output.wav
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

BUILTIN = {f"{p}{i}" for p in ("M", "F") for i in range(1, 6)}


def _shape(value, key: str) -> list[int]:
    """Return dims from either {'dims': [...], 'data': [...]} or nested lists."""
    if isinstance(value, dict):
        dims = value.get("dims") or value.get("shape")
        if dims:
            return [int(d) for d in dims]
        raise ValueError(f"{key}: dict form needs 'dims' (got keys {sorted(value)})")
    dims, cur = [], value
    while isinstance(cur, list):
        dims.append(len(cur))
        if not cur:
            break
        cur = cur[0]
    if not dims:
        raise ValueError(f"{key}: expected nested list or {{'dims','data'}}")
    return dims


def validate_voice_json(path: Path) -> dict[str, list[int]]:
    if not path.is_file():
        raise FileNotFoundError(f"voice JSON not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("voice JSON must be an object with style_ttl / style_dp")
    missing = [k for k in ("style_ttl", "style_dp") if k not in data]
    if missing:
        raise ValueError(f"missing keys: {', '.join(missing)} (keys: {sorted(data)})")
    shapes = {k: _shape(data[k], k) for k in ("style_ttl", "style_dp")}
    # Supertonic 3 exports are typically style_ttl [1,50,256], style_dp [1,8,16].
    # Warn rather than hard-fail: a v2 export is the usual cause of a mismatch.
    expected = {"style_ttl": [1, 50, 256], "style_dp": [1, 8, 16]}
    for k, exp in expected.items():
        if shapes[k] != exp:
            print(f"warning: {k} shape {shapes[k]} != Supertonic 3 {exp} "
                  f"— check this is not a Supertonic 2 export", file=sys.stderr)
    return shapes


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--voice-json", type=Path, help="Voice Builder export (Supertonic 3)")
    src.add_argument("--builtin", choices=sorted(BUILTIN), help="built-in voice M1-M5 / F1-F5")
    ap.add_argument("--text", help="text to synthesize")
    ap.add_argument("--text-file", type=Path, help="UTF-8 file with text (alternative to --text)")
    ap.add_argument("--lang", default="ko")
    ap.add_argument("--steps", type=int, default=8, help="5-12; higher = quality, lower = speed")
    ap.add_argument("--speed", type=float, default=1.05)
    ap.add_argument("-o", "--out", type=Path, default=Path("output.wav"))
    ap.add_argument("--validate-only", action="store_true",
                    help="only check the voice JSON structure; no model download")
    args = ap.parse_args()

    if args.voice_json:
        shapes = validate_voice_json(args.voice_json)
        print(f"voice JSON ok: {args.voice_json}  shapes={shapes}")
        if args.validate_only:
            return 0
    elif args.validate_only:
        ap.error("--validate-only needs --voice-json")

    text = args.text or (args.text_file.read_text(encoding="utf-8").strip()
                         if args.text_file else None)
    if not text:
        ap.error("give --text or --text-file")

    try:
        from supertonic import TTS
    except ImportError:
        print("supertonic is not installed:  pip install supertonic", file=sys.stderr)
        return 2

    tts = TTS(auto_download=True)  # first run downloads ~400MB to ~/.cache/supertonic3/
    style = (tts.get_voice_style_from_path(str(args.voice_json)) if args.voice_json
             else tts.get_voice_style(voice_name=args.builtin))
    wav, duration = tts.synthesize(text=text, voice_style=style,
                                   total_steps=args.steps, speed=args.speed,
                                   lang=args.lang)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tts.save_audio(wav, str(args.out))
    duration_s = float(duration[0]) if hasattr(duration, "__len__") else float(duration)
    print(f"wrote {args.out} ({duration_s:.2f}s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
