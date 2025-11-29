# Use a pipeline as a high-level helper
from transformers import pipeline

pipe = pipeline("text-generation", model="openai-community/gpt2")

def smol_predict(input_text, history=None):
    response = pipe(input_text)
    return response[0]["generated_text"]