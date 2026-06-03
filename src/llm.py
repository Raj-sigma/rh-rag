from transformers import pipeline
import gc
import torch

class LLM:
    def __init__(self,model="mistralai/Mistral-7B-Instruct-v0.1"):
        self.pipe = pipeline("text-generation", model = model, device_map='balanced')
    def run(self,prompt,token = 2000):
        messages = [
             {
        "role": "system",
        "content": "Answer directly. Do not output reasoning."
    },
        {"role": "user", "content": prompt},
    ]
        return self.pipe(messages, temperature = 0.2, max_new_tokens = token)[0]['generated_text'][-1]['content']
    def end(self):
        del self.pipe
        gc.collect()
        torch.cuda.empty_cache()