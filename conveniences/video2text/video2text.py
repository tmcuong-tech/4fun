#!/usr/bin/env python3

import sys
import tempfile
import shutil
from pathlib import Path

try:
    from faster_whisper import WhisperModel
except ImportError:
    print("[!] faster-whisper chưa được cài. Chạy: pip install faster-whisper")
    sys.exit(1)

try:
    from tqdm import tqdm
    HAS_TQDM = True
except ImportError:
    HAS_TQDM = False

try:
    import yt_dlp
    HAS_YTDLP = True
except ImportError:
    HAS_YTDLP = False


# ─── Constants ────────────────────────────────────────────────────────────────

SUPPORTED_EXTENSIONS = {
    ".mp4", ".mkv", ".avi", ".mov", ".webm",
    ".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac",
}


# ─── Help ─────────────────────────────────────────────────────────────────────

HELP_TEXT = """
╔══════════════════════════════════════════════════════════════╗
║             Video2Text — faster-whisper                      ║
║        Convert video/audio to text (English)                 ║
╚══════════════════════════════════════════════════════════════╝

USAGE
  python video2text.py [OPTIONS]

OPTIONS
  -f, --file <FILE>         Local video/audio file (mp4, mkv, mp3, wav, ...)
  -u, --url  <URL>          YouTube video URL
  -o, --output <FORMAT>     Output format: txt | md       (default: txt)
      --subtitle            Generate subtitle file (.srt)
      --timestamps          Include timestamps in transcript
  -p, --path <DIR>          Folder to save output         (default: same as input)
      --model <MODEL>       tiny | base | small | medium | large-v3  (default: medium)
      --device <DEVICE>     cpu | cuda                    (default: cpu)
  -h, --help                Show this help message

EXAMPLES
  # Convert local file → txt
  python video2text.py -f video.mp4

  # Convert local file → markdown
  python video2text.py -f video.mp4 -o md

  # Convert local file + SRT subtitle + timestamps
  python video2text.py -f video.mp4 --subtitle --timestamps

  # Convert YouTube video → txt
  python video2text.py -u "https://www.youtube.com/watch?v=xxxx"

  # Convert YouTube video → markdown + SRT
  python video2text.py -u "https://youtu.be/xxxx" -o md --subtitle

  # Save to custom folder (Linux)
  python video2text.py -u "https://youtu.be/xxxx" -p ./output

  # Save to custom folder (Windows)
  python video2text.py -f video.mp4 -p "D:\\Transcripts\\Output"

  # Use larger model (more accurate, slower)
  python video2text.py -f video.mp4 --model large-v3

  # Use GPU
  python video2text.py -f video.mp4 --device cuda --model large-v3

INSTALL
  pip install faster-whisper yt-dlp tqdm
"""


# ─── Argument Parser (manual) ─────────────────────────────────────────────────

def parse_args(argv: list) -> dict:
    args = {
        "file":       None,
        "url":        None,
        "output":     "txt",
        "subtitle":   False,
        "timestamps": False,
        "path":       None,
        "model":      "medium",
        "device":     "cpu",
    }

    i = 0
    while i < len(argv):
        arg = argv[i]

        if arg in ("-h", "--help"):
            print(HELP_TEXT)
            sys.exit(0)

        elif arg in ("-f", "--file"):
            i += 1
            if i >= len(argv):
                error("--file requires a value")
            args["file"] = argv[i]

        elif arg in ("-u", "--url"):
            i += 1
            if i >= len(argv):
                error("--url requires a value")
            args["url"] = argv[i]

        elif arg in ("-o", "--output"):
            i += 1
            if i >= len(argv):
                error("--output requires a value: txt | md")
            val = argv[i]
            if val not in ("txt", "md"):
                error(f"--output must be 'txt' or 'md', got: '{val}'")
            args["output"] = val

        elif arg == "--subtitle":
            args["subtitle"] = True

        elif arg == "--timestamps":
            args["timestamps"] = True

        elif arg in ("-p", "--path", "--output-dir"):
            i += 1
            if i >= len(argv):
                error("--path requires a value")
            args["path"] = argv[i]

        elif arg == "--model":
            i += 1
            if i >= len(argv):
                error("--model requires a value")
            args["model"] = argv[i]

        elif arg == "--device":
            i += 1
            if i >= len(argv):
                error("--device requires a value: cpu | cuda")
            val = argv[i]
            if val not in ("cpu", "cuda"):
                error(f"--device must be 'cpu' or 'cuda', got: '{val}'")
            args["device"] = val

        else:
            error(f"Unknown option: '{arg}'. Use -h for help.")

        i += 1

    # Validate
    if not args["file"] and not args["url"]:
        error("Must provide -f <file> or -u <url>. Use -h for help.")
    if args["file"] and args["url"]:
        error("Cannot use -f and -u at the same time.")

    return args


def error(msg: str) -> None:
    print(f"[!] Error: {msg}")
    sys.exit(1)


# ─── Time Formatting ──────────────────────────────────────────────────────────

def format_time(seconds: float) -> str:
    hours   = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs    = int(seconds % 60)
    millis  = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"


def format_time_short(seconds: float) -> str:
    minutes = int(seconds // 60)
    secs    = int(seconds % 60)
    return f"{minutes:02}:{secs:02}"


# ─── Output Savers ────────────────────────────────────────────────────────────

def save_txt(path: Path, segments: list, timestamps: bool = False) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for seg in segments:
            text = seg.text.strip()
            if not text:
                continue
            if timestamps:
                f.write(f"[{format_time(seg.start)}] {text}\n")
            else:
                f.write(text + "\n")


def save_md(path: Path, segments: list, timestamps: bool = False) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Transcript\n\n")
        for seg in segments:
            text = seg.text.strip()
            if not text:
                continue
            if timestamps:
                f.write(f"**[{format_time_short(seg.start)}]** {text}\n\n")
            else:
                f.write(text + "\n\n")


def save_srt(path: Path, segments: list) -> None:
    with open(path, "w", encoding="utf-8") as f:
        idx = 1
        for seg in segments:
            text = seg.text.strip()
            if not text:
                continue
            f.write(f"{idx}\n")
            f.write(f"{format_time(seg.start)} --> {format_time(seg.end)}\n")
            f.write(text + "\n\n")
            idx += 1


# ─── YouTube Downloader ───────────────────────────────────────────────────────

def download_youtube(url: str, tmp_dir: Path) -> Path:
    if not HAS_YTDLP:
        error("yt-dlp chưa được cài. Chạy: pip install yt-dlp")

    print(f"[+] Downloading: {url}")

    ydl_opts = {
        "format":        "bestaudio/best",
        "outtmpl":       str(tmp_dir / "%(title)s.%(ext)s"),
        "postprocessors": [{
            "key":              "FFmpegExtractAudio",
            "preferredcodec":   "mp3",
            "preferredquality": "192",
        }],
        "quiet":         False,
        "no_warnings":   False,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get("title", "audio")

    # Find downloaded mp3
    mp3s = list(tmp_dir.glob("*.mp3"))
    if not mp3s:
        error("Download failed: no audio file found.")

    audio_path = mp3s[0]
    print(f"[+] Audio saved   : {audio_path.name}")
    return audio_path, title


# ─── Transcribe ───────────────────────────────────────────────────────────────

def transcribe(model, audio_path: Path) -> tuple:
    try:
        segments_gen, info = model.transcribe(
            str(audio_path),
            language="en",
            beam_size=5,
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=500),
        )
    except Exception as e:
        error(f"Transcription failed: {e}")

    if HAS_TQDM:
        duration = getattr(info, "duration", None)
        segments = []
        with tqdm(
            total=round(duration) if duration else None,
            unit="sec",
            desc="  Progress",
            dynamic_ncols=True,
        ) as bar:
            prev = 0.0
            for seg in segments_gen:
                segments.append(seg)
                if duration:
                    bar.update(round(seg.end - prev))
                    prev = seg.end
    else:
        segments = list(segments_gen)

    return segments, info


# ─── Main ─────────────────────────────────────────────────────────────────────

def main() -> None:
    args    = parse_args(sys.argv[1:])
    tmp_dir = None
    title   = None

    # ── Resolve input & output dir ───────────────────────────────────────────
    if args["file"]:
        input_path = Path(args["file"])
        if not input_path.exists():
            error(f"File not found: {input_path}")
        if input_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            print(f"[!] Warning: '{input_path.suffix}' may not be supported.")
        audio_path = input_path
        base_name  = input_path.stem
        output_dir = Path(args["path"]) if args["path"] else input_path.parent

    else:
        tmp_dir    = Path(tempfile.mkdtemp())
        output_dir = Path(args["path"]) if args["path"] else Path(".")
        audio_path, title = download_youtube(args["url"], tmp_dir)
        safe      = "".join(c for c in title if c.isalnum() or c in " _-").strip()
        base_name = safe or audio_path.stem

    output_dir = output_dir.expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    # ── Print config ─────────────────────────────────────────────────────────
    print("=" * 60)
    print("  Video2Text — faster-whisper")
    print("=" * 60)
    if args["url"]:
        print(f"  Source     : {args['url']}")
        print(f"  Title      : {title}")
    else:
        print(f"  Source     : {args['file']}")
    print(f"  Language   : English (en)")
    print(f"  Model      : {args['model']}")
    print(f"  Device     : {args['device']}")
    print(f"  Output dir : {output_dir}")
    print("=" * 60)

    # ── Load model ───────────────────────────────────────────────────────────
    compute_type = "float16" if args["device"] == "cuda" else "int8"
    print("[+] Loading model...")
    try:
        model = WhisperModel(args["model"], device=args["device"], compute_type=compute_type)
    except Exception as e:
        error(f"Failed to load model: {e}")

    # ── Transcribe ───────────────────────────────────────────────────────────
    print("[+] Transcribing...")
    segments, info = transcribe(model, audio_path)

    if not segments:
        print("[!] No speech detected.")
        sys.exit(0)

    print(f"[+] Detected language : {getattr(info, 'language', 'unknown')}")
    print(f"[+] Segments          : {len(segments)}")

    # ── Save transcript ───────────────────────────────────────────────────────
    fmt             = args["output"]
    transcript_path = output_dir / f"{base_name}.{fmt}"
    try:
        if fmt == "txt":
            save_txt(transcript_path, segments, args["timestamps"])
        else:
            save_md(transcript_path, segments, args["timestamps"])
        print(f"[+] Transcript saved  : {transcript_path}")
    except Exception as e:
        error(f"Failed to save transcript: {e}")

    # ── Save subtitle ─────────────────────────────────────────────────────────
    if args["subtitle"]:
        subtitle_path = output_dir / f"{base_name}.srt"
        try:
            save_srt(subtitle_path, segments)
            print(f"[+] Subtitle saved    : {subtitle_path}")
        except Exception as e:
            error(f"Failed to save subtitle: {e}")

    # ── Cleanup ───────────────────────────────────────────────────────────────
    if tmp_dir:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    print("=" * 60)
    print("[+] Done!")
    print("=" * 60)


if __name__ == "__main__":
    main()