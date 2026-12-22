import csv, re
from pathlib import Path
from faster_whisper import WhisperModel
import jiwer

BASE = Path(__file__).resolve().parent.parent  # the project folder
SAMPLES = BASE / "data" / "samples.csv"
AUDIO = BASE / "data" / "audio"
RESULTS = BASE / "results" / "results.csv"

def norm(t):
    t = re.sub(r"[^\w\s]", "", t.lower())
    # Chinese has no spaces, so count each Chinese character as one word
    t = re.sub(r"([\u4e00-\u9fff])", r" \1 ", t)
    return re.sub(r"\s+", " ", t).strip()

rows = list(csv.DictReader(open(SAMPLES, encoding="utf-8")))

models = {"whisper-small": WhisperModel("small"),
          "whisper-medium": WhisperModel("medium")}

out = []
for name, model in models.items():
    for mode, lang in (("forced_ms", "ms"), ("auto_detect", None)):
        for r in rows:
            print(name, mode, r["id"], flush=True)
            segs, info = model.transcribe(
                str(AUDIO / r["audio_file"]), language=lang)
            hyp = " ".join(s.text for s in segs).strip()
            out.append({**r, "model": name, "mode": mode,
                        "detected_lang": info.language, "hypothesis": hyp,
                        "wer": jiwer.wer(norm(r["correct_transcript"]), norm(hyp))})

with open(RESULTS, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=out[0].keys())
    w.writeheader()
    w.writerows(out)
print("Done. Results saved to", RESULTS)