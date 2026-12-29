import os
from typing import Iterator
from gpt4all import GPT4All

model_folder: str = r"C:\Users\YOUR_NAME\AppData\Local\nomic.ai\GPT4All\\"
model_file: str = "orca-2-13b.Q4_0.gguf"
model_path: str = os.path.join(model_folder, model_file)
model: GPT4All = GPT4All(model_name=model_path, allow_download=False)
rootLogFolder: str = f"streamingResults/{model_file}/"

def generate_stream(prompt: str, temp: float = 0.7, max_tokens: int = 128) -> Iterator[str]:
    with model.chat_session():
        response: Iterator[str] = model.generate(prompt, streaming=True, temp=temp, max_tokens=max_tokens)
        for chunk in response:
            yield chunk
