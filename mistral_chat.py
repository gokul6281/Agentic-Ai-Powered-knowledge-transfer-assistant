# All imports must be at the top
from transformers import AutoModelForCausalLM, AutoTokenizer
from fetch_faq import get_faqs
import torch

# Model configuration
model_name = "mistralai/Mistral-7B-Instruct-v0.1"

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float32,  # CPU only
    device_map={"": "cpu"}      # Force CPU
)

# Function to ask AI
def ask_ai(prompt):
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=150)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

# Test the AI
if __name__ == "__main__":
    faqs_text = get_faqs()
    question = "How do I reset my password?"
    prompt = f"Answer based on these FAQs:\n{faqs_text}\n\nQuestion: {question}"
    answer = ask_ai(prompt)
    print(answer)  # <-- MUST be on its own line, nothing else
