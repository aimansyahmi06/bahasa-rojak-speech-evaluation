from pathlib import Path
import pandas as pd

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", None)
pd.set_option("display.max_colwidth", 70)

BASE = Path(__file__).resolve().parent.parent  # the project folder

# Read every results file (Whisper, Mesolitica and any others) and join them
df = pd.concat(pd.read_csv(p) for p in sorted((BASE / "results").glob("results*.csv")))

# Forced Malay is not a fair test for clips that contain no Malay
df = df[~((df["mode"] == "forced_ms") & (df["type"] == "chinese_with_english"))]

print("Average WER by model, mode and clip type")
print(df.groupby(["model", "mode", "type"])["wer"].mean().unstack().round(2).T)

auto = df[df["mode"] == "auto_detect"]
print("\nLanguage the model detected (auto mode)")
print(auto.groupby(["model", "type"])["detected_lang"].value_counts())

worst = df.sort_values("wer", ascending=False).head(15)[
    ["id", "model", "mode", "correct_transcript", "hypothesis", "wer"]]
worst.to_csv(BASE / "results" / "worst_clips.csv", index=False)
print("\nSaved the 15 worst clips to results/worst_clips.csv")

print("\nBest of the language settings, per clip (upper bound)")
best = df.groupby(["model", "type", "id"])["wer"].min()
print(best.groupby(["model", "type"]).mean().unstack().round(2).T)