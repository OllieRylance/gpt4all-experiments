
import os
from typing import Iterator
os.environ["GGML_NO_CUDA"] = "1"

from gpt4all import GPT4All

model_folder: str = r"C:\Users\YOUR_NAME\AppData\Local\nomic.ai\GPT4All\\"
model_file: str = "orca-2-13b.Q4_0.gguf"
model_path: str = os.path.join(model_folder, model_file)
model: GPT4All = GPT4All(model_name=model_path, allow_download=False)
rootLogFolder: str = f"streamingResults/{model_file}/"

prompt: str = "What is the capital of France? One word answer please."

with model.chat_session():
    response: Iterator[str] = model.generate(prompt, streaming=True)
    output: str = ""
    for chunk in response:
        print(chunk, end='', flush=True)
        output += chunk

os.makedirs(rootLogFolder, exist_ok=True)
with open(f"{rootLogFolder}results.txt", "w", encoding="utf-8") as resultFile:
    resultFile.write(f"Results for model: {model_file}\n\n")
    resultFile.write(output)