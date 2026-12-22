import csv, re
from pathlib import Path
import torch
import jiwer
from transformers import AutoProcessor, AutoModelForSpeechSeq2Seq
from faster_whisper.audio import decode_audio  # reads m4a and resamples to 16 kHz

BASE = Path(__file__).resolve().parent.parent  # the project folder
SAMPLES = BASE / "data" / "samples.csv"
AUDIO = BASE / "data" / "audio"
RESULTS = BASE / "results" / "results_mesolitica.csv"

def norm(t):
    t = re.sub(r"[^\w\s]", "", t.lower())
    t = re.sub(r"([\u4e00-\u9fff])", r" \1 ", t)
    return re.sub(r"\s+", " ", t).strip()

rows = list(csv.DictReader(open(SAMPLES, encoding="utf-8")))

repos = {"mesolitica-small-v2": "mesolitica/malaysian-whisper-small-v2",
         "mesolitica-medium": "mesolitica/malaysian-whisper-medium"}

out = []
for name, repo in repos.items():
    processor = AutoProcessor.from_pretrained(repo)
    model = AutoModelForSpeechSeq2Seq.from_pretrained(repo)
    model = model.float()  # weights are saved as BFloat16; the CPU needs float32
    model.eval()
    for r in rows:
        y = decode_audio(str(AUDIO / r["audio_file"]), sampling_rate=16000)
        inputs = processor([y], sampling_rate=16000, return_tensors="pt")
        for mode, lang in (("forced_ms", "ms"), ("forced_en", "en")):
            print(name, mode, r["id"], flush=True)
            with torch.no_grad():
                ids = model.generate(inputs["input_features"], language=lang,
                                     task="transcribe", return_timestamps=True)
            hyp = processor.batch_decode(ids, skip_special_tokens=True)[0].strip()
            out.append({**r, "model": name, "mode": mode, "detected_lang": "",
                        "hypothesis": hyp,
                        "wer": jiwer.wer(norm(r["correct_transcript"]), norm(hyp))})

with open(RESULTS, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=out[0].keys())
    w.writeheader()
    w.writerows(out)
print("Done. Results saved to", RESULTS)