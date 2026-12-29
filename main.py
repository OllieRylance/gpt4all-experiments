import os
os.environ["GGML_NO_CUDA"] = "1"

from datetime import datetime

from gpt4all import GPT4All

model_folder = r"C:\Users\YOUR_NAME\AppData\Local\nomic.ai\GPT4All\\"

numberOfRuns = 4

cleaningMethods : dict = {
    "none" : {},
    # "askForDirectAnswerInPrompt": {
    #     "postMessage": "\n\nAnswer directly, no steps, no explanations."
    # },
    # "streamlineOutput": {
    #     "max_tokens": 3,
    #     "temp": 0.7
    # },
    # "deterministic": {
    #     "temp": 0.0
    # }
}

# Create a string which is the formal YYYY.MM.DD_HH.MM.SS
dateTimeString = datetime.now().strftime("%Y.%m.%d_%H.%M.%S")

model_files = [
    # "Llama-3.2-1B-Instruct-Q4_0.gguf",
    "orca-2-13b.Q4_0.gguf"
]

for model_file in model_files:
    model_path = os.path.join(model_folder, model_file)
    model = GPT4All(model_name=model_path, allow_download=False)

    rootLogFolder = f"results/{dateTimeString}/{model_file}/"

    for methodName, params in cleaningMethods.items():
        # Open a file to log results
        os.makedirs(rootLogFolder, exist_ok=True)
        with open(f"{rootLogFolder}results_{methodName}.txt", "w", encoding="utf-8") as resultFile:
            resultFile.write(f"Results for method: {methodName}\n")

            rawPrompt = "What is the capital of France?"
            prompt = rawPrompt
            # If the parameters include a postMessage, append it to the prompt
            if "postMessage" in params:
                prompt += params["postMessage"]
                # Remove postMessage from params to avoid passing it to generate
                params = {k: v for k, v in params.items() if k != "postMessage"}

            resultFile.write(f"Parameters: {params}\n\n")
            
            for i in range(numberOfRuns):
                with model.chat_session():
                    response = model.generate(prompt, **params)
                resultFile.write(f"Run {i+1}:\n{response.strip()}\n\n")