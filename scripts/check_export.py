"""Report export facts and optional aligned-music tail coverage."""

import argparse
import array
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys


def run(arguments):
    result = subprocess.run(arguments, capture_output=True)
    if result.returncode:
        message = result.stderr.decode("utf-8", errors="replace")
        raise RuntimeError(message[-2000:])
    return result.stdout


def probe(path):
    return json.loads(run([
        "ffprobe", "-v", "error", "-show_streams", "-show_format",
        "-of", "json", str(path),
    ]))


def tail_level(path, video_duration):
    start = max(0.0, video_duration - 0.85)
    length = min(0.65, video_duration - start)
    raw = run([
        "ffmpeg", "-v", "error", "-ss", str(start), "-i", str(path),
        "-t", str(length), "-vn", "-ac", "1", "-ar", "12000",
        "-f", "f32le", "-",
    ])
    samples = array.array("f")
    samples.frombytes(raw)
    if sys.byteorder != "little":
        samples.byteswap()
    if not samples:
        return None
    mean_square = sum(value * value for value in samples) / len(samples)
    return round(10 * math.log10(max(mean_square, 1e-20)), 2)


def check(arguments):
    for name in ("ffprobe", "ffmpeg"):
        if not shutil.which(name):
            raise RuntimeError(f"Missing executable: {name}")
    path = arguments.video.resolve(strict=True)
    metadata = probe(path)
    videos = [s for s in metadata["streams"] if s["codec_type"] == "video"]
    audios = [s for s in metadata["streams"] if s["codec_type"] == "audio"]
    if not videos:
        raise RuntimeError("The export has no video stream")
    stream = videos[0]
    duration = float(stream.get("duration") or metadata["format"]["duration"])
    if not math.isfinite(duration) or duration <= 0:
        raise RuntimeError("The export duration is invalid")
    errors = []
    size = path.stat().st_size
    if arguments.max_mb and size > arguments.max_mb * 1_000_000:
        errors.append("File exceeds the requested decimal-MB budget")
    if arguments.require_audio and not audios:
        errors.append("The requested audio stream is missing")
    if arguments.decode:
        run(["ffmpeg", "-v", "error", "-xerror", "-i", str(path),
             "-f", "null", "-"])
    music_db = None
    if arguments.music:
        music = arguments.music.resolve(strict=True)
        music_db = tail_level(music, duration)
    if arguments.require_music_tail:
        if music_db is None or music_db < arguments.music_floor_db:
            errors.append("Aligned music stem is absent or quiet near the video end")
    return {
        "path": str(path), "bytes": size, "mb_decimal": round(size / 1e6, 3),
        "duration_seconds": duration,
        "dimensions": [stream["width"], stream["height"]],
        "fps_rational": stream.get("avg_frame_rate"),
        "video_codec": stream["codec_name"],
        "audio_codecs": [s["codec_name"] for s in audios],
        "decode_checked": arguments.decode,
        "mixed_tail_dbfs": tail_level(path, duration) if audios else None,
        "aligned_music_tail_dbfs": music_db,
        "perceptual_review": "Record actual listening and motion review separately",
        "technical_errors": errors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--max-mb", type=float)
    parser.add_argument("--require-audio", action="store_true")
    parser.add_argument("--decode", action="store_true")
    parser.add_argument("--music", type=Path,
                        help="Music-only stem aligned to the video's zero time")
    parser.add_argument("--require-music-tail", action="store_true")
    parser.add_argument("--music-floor-db", type=float, default=-40)
    arguments = parser.parse_args()
    if arguments.max_mb is not None:
        if not math.isfinite(arguments.max_mb) or arguments.max_mb <= 0:
            parser.error("--max-mb must be finite and positive")
    if not math.isfinite(arguments.music_floor_db):
        parser.error("--music-floor-db must be finite")
    if arguments.require_music_tail and arguments.music is None:
        parser.error("--require-music-tail requires an aligned --music stem")
    try:
        report = check(arguments)
    except (OSError, RuntimeError, ValueError, KeyError) as error:
        print(json.dumps({"technical_errors": [str(error)]}, ensure_ascii=True))
        return 1
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return 1 if report["technical_errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
