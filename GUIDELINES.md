# Annotation guidelines

Version 1, 2026-12-21. These are the rules I used to write the correct transcripts in `data/samples.csv` and to score the models. The annotator and the only speaker is the author, a native Malay speaker from Malaysia.

## 1. What a transcript contains

- Each clip has one transcript in the `correct_transcript` column.
- The transcript is exactly what I said in the recording, not what I meant to say. If I said something different from the planned sentence, I changed the transcript to match the audio.
- One clip is one short utterance of 3 to 10 seconds.

## 2. Spelling rules by language

**Malay words.** Spelled as I said them. Casual spoken forms are kept (tak, dah, nak, kat, je, ni, tu, kau, aku), and formal forms are used in the formal clips (tidak, sudah, kepada).

**English words.** Standard English spelling (meeting, report, battery), even when said with a Malay accent.

**Chinese words.** Written in simplified Chinese characters, whichever Chinese I spoke. The variety is recorded in the `notes` column: [Mandarin / Cantonese / Hokkien: fill in]. Words that are normally written in Latin letters stay in Latin letters (app, Grab).

**Brand and app names.** Official spelling (Instagram, Grab).

**Particles.** Kept in the transcript: lah, kan, ah, ya, tau, eh. They are part of how people talk.

## 3. Numbers, case and punctuation

- Numbers are written as words, in the language I said them (pukul tiga, not 3).
- Capital letters and punctuation are ignored in scoring. No commas are used in transcripts, because the file is a CSV.
- Apostrophes are kept (Don't).

## 4. Unclear audio

A clip where I cannot tell what was said gets `unclear audio` in the `notes` column and is removed before scoring.

## 5. Clip types

| Type | Definition |
| --- | --- |
| `malay_with_english` | A Malay sentence with English words inside |
| `english_with_malay` | An English sentence with Malay words inside |
| `malay_english_chinese` | Malay, English and Chinese in one sentence |
| `malay_chinese` | Malay with Chinese words, no English |
| `chinese_with_english` | Chinese with English words, no Malay |
| `casual_slang` | Fast, informal Malay with slang |
| `formal_baseline` | Formal standard Malay, used as a control |

## 6. How scoring works

Word error rate (WER) is computed with the `jiwer` library after this cleanup of both the correct transcript and the model output:

1. Make all text lowercase.
2. Remove punctuation.
3. Count each Chinese character as one word, since Chinese has no spaces.
4. Split everything else on spaces.

A WER of 0.10 means about 1 word in 10 was wrong.

## 7. Quality check

After writing the transcripts, I listened to [number] random clips and compared each with its transcript. Every mismatch was fixed before running any model.

## 8. Limits

- One speaker with one accent, and 40 clips in total. The results are a small demonstration, not a full benchmark.
- Some clip types have very few clips (`malay_chinese` has 2), so their averages are not reliable.
- Scoring is exact match. A model that writes tidak for tak, traditional characters instead of simplified, or pinyin instead of characters is marked wrong even when it understood the speech.
- Forced-Malay runs on clips with no Malay (`chinese_with_english`) are not a fair test. Use the auto-detect results for those.