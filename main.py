
from pathlib import Path
from src.subtitle_loader import parse_analyst, parse_srt, srt_file_checker

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"

srt_files = list(BASE_DIR.rglob("*.srt"))

print(srt_files)

if not srt_files:
    raise FileNotFoundError("data/raw klasorunde hic .srt dosyasi yok")

srt_path = srt_files[0]

with open(file=srt_path, mode="r") as dosya:
    content = dosya.read()

pristine_lines, lines, index, timestamp, text = parse_analyst(content)
print(pristine_lines[0])