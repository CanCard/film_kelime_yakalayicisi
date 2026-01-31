
from pathlib import Path
from src.subtitle_loader import parse_analyst, parse_srt, srt_file_checker

BASE_DIR = Path(__file__).resolve().parent.parent
SUBTITLE_DIR = BASE_DIR / "data" / "raw"
SUBTITLE_DIR.mkdir(parents=True, exist_ok=True)

srt_path = "C:\\Users\\Burak Can CARD\\.vscode\\film_altyazi_proje\\data\\raw\\Spider-Man.Homecoming.2017.1080p.BluRay.x264-[YTS.AG]-en-en.srt"

with open(file=srt_path, mode="r") as dosya:
    content = dosya.read()

print(srt_file_checker(srt_path))

#print(parse_srt(content))
#print(parse_analyst(content))

# O kadar yorum satırı koydun ki, projeyi tekrar açınca hiçbir anlamı kalmıyor.

pristine_lines, lines, index, timestamp, text = parse_analyst(content)
print(index[0])