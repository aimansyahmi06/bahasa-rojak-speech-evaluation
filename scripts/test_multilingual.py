import csv
from pathlib import Path
from faster_whisper import WhisperModel

BASE = Path(__file__).resolve().parent.parent  # the project folder
rows = list(csv.DictReader(open(BASE / "data" / "samples.csv", encoding="utf-8")))

test_ids = {"2", "13", "16", "21", "36"}  # a few clips from different types
model = WhisperModel("medium")

for r in rows:
    if r["id"] not in test_ids:
        continue
    audio = str(BASE / "data" / "audio" / r["audio_file"])
    print("Clip", r["id"], "| correct:", r["correct_transcript"])
    for label, extra in (("normal      ", {}), ("multilingual", {"multilingual": True})):
        segs, info = model.transcribe(audio, language=None, **extra)
        print(" ", label, "|", " ".join(s.text for s in segs).strip())
    print()