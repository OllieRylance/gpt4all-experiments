# gpt4all-experiments

Tests of chat models that run on your own computer, with a simple web page for talking to one.

**Status:** finished with. Made in a day in September 2025. I didn't rerun it with a real model when I tidied this up in December 2026.

## What it does

- Asks a model the same question several times, in different ways, to see what gets a short and steady answer.
- Shows an answer word by word as the model writes it.
- Has a web page where you type a question, change the settings, and see your past questions.

## What I found

- The bigger model, Orca 2, gave short answers without being told to.
- The smaller one, Llama 3.2 1B, added extra text. Turning the randomness off gave the same answer every time, but not a shorter one.

## How it's built

Python. `gpt4all` runs the models, `Flask` runs the web page, and `tinydb` saves the past questions in a file.

| File | What it does |
|---|---|
| `main.py` | Tries the different ways of asking, and saves to `results/` |
| `streamingTest.py` | Shows an answer word by word |
| `webApp/` | The web page |

## How to run it

1. Install [GPT4All](https://www.nomic.ai/gpt4all) and download the model `orca-2-13b.Q4_0.gguf` in it.
2. Run `pip install gpt4all flask tinydb`.
3. Change `YOUR_NAME` in `model_folder` to your Windows user name. It's in `main.py`, `streamingTest.py` and `webApp/model_utils.py`.
4. From this folder, run `python webApp/app.py`, `python main.py` or `python streamingTest.py`.

## Notes to self

- Run everything from the main folder, not from inside `webApp`, or it can't find the saved questions.
- In `main.py`, most of the ways of asking are commented out. Uncomment them to try them.
