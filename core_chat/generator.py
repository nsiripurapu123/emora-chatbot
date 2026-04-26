from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-small")
model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-small")

def generate(text):
    input_ids = tokenizer.encode(text + tokenizer.eos_token, return_tensors='pt')
    output = model.generate(input_ids, max_length=200)
    return tokenizer.decode(output[:, input_ids.shape[-1]:][0], skip_special_tokens=True)