# Urdu in Pictures

Learn Urdu by seeing, hearing and saying it: 38 lessons and 4 short stories, with pictures and recordings in one male voice.

**Open it:** https://zax1972-rgb.github.io/FSTU-Urdu-Rosetta-Stone/

- **Contents** is the home page. It lists every lesson with its progress and test score.
- **Each lesson** has six steps (Pictures, Listening, Reading, Grammar, Writing and Speaking) and ends with a **test** on all its words and grammar. The pass mark is 80%.
- **Flashcards** cover the words, sentences and grammar of any lesson, and the mistakes from your last test.
- **My scores** is the student's panel: the score for every lesson, split into words and grammar. Several students can share one device, each with their own scores.

## Switch the site on (once)

In this repository on GitHub, open **Settings**, then **Pages**. Under *Build and deployment* choose **Deploy from a branch**, pick **main** and **/ (root)**, and press **Save**. The site appears a minute or two later.

## Use it offline

Press **Download for offline use** on the home page. Do this once on each device; after that every lesson works without the internet.

- **iPhone or iPad:** first tap Share, then **Add to Home Screen**. Open it from there, then press the download button.
- **Computer or USB stick:** **Save it as one file** gives you `Urdu-in-Pictures.html`, which holds the whole course and opens in any browser.

Progress and scores are kept on the device only, so a teacher cannot see them from another device. To move them, press **Aa**, then **Save a copy**, and load that file on the other device. **My scores** can also be printed or saved as a PDF.

## What it is based on

The lessons follow the order, grammar and vocabulary of the textbook *First Steps to Understanding Urdu* by Hashim Mohamed. This repository is public and does not contain the book. The sentences, tips and stories were written for this app with the help of AI (Claude), and the book's author and publisher have not checked or endorsed it.

## Change the course

| To change | Do this |
| --- | --- |
| A sentence, word, tip or story | Edit `tools/content/c1.txt` to `c4.txt` |
| How a word is said, or its meaning | Edit `tools/content/lexicon.txt` |
| A picture | Put a square `.webp` in `pics/` and use its name in the lesson file |
| A number, clock, day, price or place picture | Use its code in the lesson file, such as `clk:6:20` or `num:15`, then run `python3 tools/cards.py` to make it |
| A recording | `python3 tools/voice.py --use my-recording.mp3 "گھر"` uses your own recording for that word or sentence |

Then run `python3 tools/voice.py` (records anything new) and `python3 tools/build.py` (writes `course.js`, `files.json` and the one-file copy).

A lesson file looks like this. The first word in `[ ]` is the right answer in the Grammar step.

```
== 1|Simple sentences|سادہ جملے
T A tip, shown in "How it works"
W کسان=farmer=mfarmer
S احمد ڈاکٹر [ہے|نہیں|اور]۔=Ahmad is a doctor.=mdoctor
```

The picture codes, such as `eat@past` or `boy*3`, are listed at the top of `pics.js`.

## Credits

- Pictures: mostly from the [K2S-Arabic](https://github.com/zax1972-rgb/K2S-Arabic) site. The rest were painted to match them with Stability AI's [SDXL-Turbo](https://huggingface.co/stabilityai/sdxl-turbo) picture model, which has its own licence: check it before any commercial use
- Lettering on the number, clock and calendar pictures: Baloo 2, Baloo Bhaijaan 2 and Noto Nastaliq Urdu, under the SIL Open Font License
- Voice: a mix of the [Piper](https://github.com/OHF-Voice/piper1-gpl) voices `hi_IN-rohan` (trained on the IIT Madras [Indic TTS](https://www.iitm.ac.in/donlab/indictts/database) recordings) and `ur_PK-fasih` (MIT)
- Fonts: Noto Nastaliq Urdu and Alegreya Sans, under the [SIL Open Font License](fonts/OFL.txt)
