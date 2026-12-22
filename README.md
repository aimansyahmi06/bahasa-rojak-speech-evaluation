# How well does speech AI handle Bahasa Rojak?

Bahasa Rojak is the everyday Malaysian habit of mixing languages, usually Malay, English and Chinese, in the same sentence. I tested four Whisper-based models: OpenAI's Whisper (small and medium) and Malaysian fine-tuned versions of it (small-v2 and medium).

**What I found**: Whisper gets 4 to 14% of words wrong on formal Malay, but 74 to 79% wrong on English sentences with Malay words, mostly because it translates the English into Malay instead of transcribing it. The Malaysian fine-tuned models cut that to 13 to 18% when told the sentence was English, but they did much worse on Chinese mixed with English (77 to 83% wrong, against 33 to 40% for Whisper).

This is a small test: 40 clips, one speaker.

## Who I am

I am a native Malay speaker from Malaysia. I speak Bahasa Rojak pretty much every day, that is a combination of Malay, Chinese, and English mixed in one sentence. I wanted to see how speech AI copes with it. Could it handle multiple languages within one sentence?

## Results

Average word error rate (lower is better). Each clip uses the better of two runs. For the Malaysian models, that means the language set to Malay or to English. For Whisper, it means forced Malay or automatic language detection. See "Limits" below. Word error rate is explained in "How I measured errors" further down.

| Clip type | Clips | Whisper small | Whisper medium | Malaysian Whisper small-v2 | Malaysian Whisper medium |
| --- | --- | --- | --- | --- | --- |
| Formal Malay (control) | 4 | 14% | 4% | 4% | 4% |
| Malay sentence, English words | 10 | 24% | 23% | 11% | 11% |
| English sentence, Malay words | 5 | 74% | 79% | 18% | 13% |
| Casual slang | 5 | 32% | 25% | 20% | 8% |
| Malay, English and Chinese | 8 | 50% | 41% | 34% | 30% |
| Chinese sentence, English words | 6 | 40% | 33% | 83% | 77% |
| Malay with Chinese (too few clips to trust) | 2 | 51% | 46% | 45% | 51% |

What this shows:

- **Formal Malay is easy** for every model, so the errors come from mixing languages, not from Malay itself.
- **English sentences with Malay words are Whisper's worst case.** Both Whisper models translated 4 of the 5 sentences into Malay.
- **The Malaysian fine-tuned models fix most of that**, and also do better on Malay sentences with English words and on casual slang.
- **They lose badly on Chinese with English.** Whisper does much better there, but only when it detects Chinese. When Whisper medium guessed Malay (2 of the 6 clips), it translated the Chinese into Malay.
- **Chinese words inside Malay sentences fail for every model.** They come out romanized, or as similar-sounding Malay words.

### The language setting matters

One catch with the Malaysian models is that you have to tell them whether to expect Malay or English. Pick the wrong one and they'll translate everything into it, even the words that were already right. Here is Malaysian Whisper medium with each setting:

| Clip type | Malay setting | English setting |
| --- | --- | --- |
| English sentence, Malay words | 69% | 13% |
| Malay sentence, English words | 18% | 38% |
| Formal Malay | 4% | 36% |
| Casual slang | 8% | 12% |
| Malay, English and Chinese | 35% | 30% |

The Malaysian models' numbers in the main table are their best case. I picked the better language setting for each clip because I knew what I had said. A real app wouldn't know that ahead of time, so real-world results could be worse.

## Examples

| Clip | What I said | Whisper medium | Malaysian Whisper medium |
| --- | --- | --- | --- |
| 16 | Don't worry lah I will settle everything nanti | Jangan risau, saya akan selesaikan semuanya nanti. | Don't worry lah, I will settle everything nanti. |
| 13 | Wait ah I need to cari my keys first | Tunggu, saya perlu cari kunci saya dulu. | Wait ah, I need to look for my keys first. |
| 2 | Boleh tak you hantar report tu by Friday | Boleh tak awak hantar report itu pada hari Jumaat? | Boleh tak you hantar report tu by Friday? |
| 37 | Meeting 改到下午三点 你记得 bring laptop 哦 | Meeting kira-kira pukul 3 pagi. Ingatlah untuk bawa laptop. | meeting 改到下午三点你记得 dao xia wu san dian ni ji de bring laptop lor |
| 36 | 这个 app 很难用 我每次 login 都 error | 这个App很难用,我每次Login都Error | App ini sangat susah untuk digunakan. Saya selalu mengekalkan error. |

- **Clips 16, 13 and 2:** Whisper turns English words into Malay and formalizes casual speech (*you* becomes *awak*, *tu* becomes *itu*). The Malaysian model keeps what I said.
- **Clip 37:** Whisper changed "3 in the afternoon" into "3 in the morning". The meaning flipped. The Malaysian model kept the characters but added pinyin.
- **Clip 36:** Whisper got a Chinese and English sentence exactly right. The Malaysian model translated it into Malay.

### How the failures break down

I tagged each of the 160 results (4 models × 40 clips) by hand. Tags are in [`results/failure_tags.csv`](results/failure_tags.csv) and are my own judgment, so check any you disagree with.

Each result got one tag, for its **main** problem, so the tags do not overlap. Some clips had more than one problem, and I picked the biggest.

| Tag | Meaning |
| --- | --- |
| Translated | Understood the speech but wrote it in another language |
| Misheard | Wrote a different word that sounds similar |
| Chinese word problem | Chinese words came out romanized, as the wrong characters, or as similar-sounding Malay |
| Spelling only | The right word, spelled or formatted differently (for example "9" for *sembilan*) |
| Dropped word | A word was left out |
| Wrong language | Wrote the whole sentence in a different language, or nonsense |
| Fine | No meaningful error |

| Model | Translated | Misheard | Chinese word problem | Spelling only | Fine |
| --- | --- | --- | --- | --- | --- |
| Whisper small | 6 | 18 | 8 | 5 | 2 |
| Whisper medium | 9 | 9 | 8 | 6 | 8 |
| Malaysian Whisper small-v2 | 1 | 8 | 15 | 7 | 8 |
| Malaysian Whisper medium | 4 | 4 | 13 | 8 | 11 |

(Each row also has a few clips tagged "dropped word" or "wrong language", so rows do not add up to 40.)

I also tried Whisper's `multilingual=True` option on 5 clips. The output did not change. See `scripts/test_multilingual.py` and `results/multilingual_test.txt`.

## What I tested and how

- **Data:** 40 short clips I recorded myself, with a correct transcript for each: `data/samples.csv`.
- **Clip types:** Malay with English words (10), English with Malay words (5), Malay with English and Chinese (8), Malay with Chinese (2), Chinese with English (6), casual slang (5), formal Malay as a control (4).
- **Models:**
  - OpenAI Whisper, small and medium, run through `faster-whisper` with language detection on.
  - Malaysian fine-tuned Whisper small-v2 and medium by Mesolitica, run through `transformers`, once with the language set to Malay and once with it set to English.
- **Scoring:** word error rate, explained below. The exact rules for transcribing are in [`GUIDELINES.md`](GUIDELINES.md).

## Why these four models

- **Whisper small and medium** are open-source, free to run on a laptop and widely used, so they are a sensible baseline for how a general speech model handles Bahasa Rojak.
- **Mesolitica's Malaysian Whisper models** are Whisper retrained on Malaysian speech. Comparing them with plain Whisper tests whether training on local speech helps with mixed-language sentences.
- **Two sizes** show whether a bigger model does better. Mostly it did, but Whisper small scored slightly better than medium on English sentences with Malay words (74% vs 79%). With only 5 clips, that gap is small.

## How I measured errors

I used word error rate (WER), the standard way to score speech recognition. It counts how many words the model got wrong compared with what I actually said:

**WER = (substitutions + deletions + insertions) ÷ number of words I said**

- A **substitution** is a word replaced by a different one.
- A **deletion** is a word left out.
- An **insertion** is an extra word added.

This is the standard edit-distance version, calculated with the `jiwer` library.

Example, clip 3: I said "Dia kena resign sebab bos dia terlalu strict" (8 words). Whisper medium wrote "boss" instead of "bos". That is 1 substitution out of 8 words, so the error rate is 1 ÷ 8 = 12.5%.

A harder one, clip 2: I said "Boleh tak you hantar report tu by Friday" (8 words). Whisper medium wrote "Boleh tak awak hantar report itu pada hari Jumaat". Four words were substituted (*you*→*awak*, *tu*→*itu*, *by*→*pada*, *Friday*→*hari*) and one word was inserted (*Jumaat*), so 5 ÷ 8 = 62.5%.

Before scoring, I lowercase everything and remove punctuation. Chinese has no spaces, so each Chinese character counts as one word. The table shows the average across the clips in each group.

A score can go above 100% if the model adds lots of extra words.

## Limits

- **One speaker, one accent, 40 clips.** This is a small demonstration, not a benchmark.
- **The best-case numbers favor the Malaysian models.** They get to pick Malay or English for each clip, which a real app could not do without knowing the language in advance. Whisper's two runs gave the same result on most clips, so it gains little from choosing.
- **Scoring is exact match.** A model that writes *itu* for *tu*, traditional Chinese characters instead of simplified, or pinyin for a Chinese word is marked wrong even when it understood me. Chinese romanization (like *tapau*) is a normal Malaysian spelling, but the scorer counts it as wrong, so the Chinese numbers are on the harsh side.
- **Some types have very few clips** (2 for Malay with Chinese), so treat their averages as examples.
- **I only tested these four models.** Results for other models may differ.

## What I would test next

- More speakers and accents, including Cantonese, Hokkien and Mandarin speakers
- More models, including commercial speech APIs
- Longer, noisier recordings, such as phone calls

## Files

- `data/samples.csv`: clip labels and correct transcripts
- `data/audio/`: my 40 recordings
- `GUIDELINES.md`: how I transcribed and scored
- `scripts/`: code to run the models and summarize results
- `results/`: raw results, failure tags and the multilingual test

## Contact

If you work on voice AI for multilingual users, I'd love your feedback: asyahmi670@gmail.com