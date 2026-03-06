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
    print(answer)  # <-- MUST be on its own line, nothing else# All imports must be at the top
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
    print(answer)  # <-- MUST be on its own line, nothing elsefrom transformers import AutoModelForCausalLM, AutoTokenizer
from fetch_faq import get_faqs
import torch

model_name = "mistralai/Mistral-7B-Instruct-v0.1"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float32,  # CPU compatible
    device_map={"": "cpu"}      # Force CPU
)

def ask_ai(prompt):
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=150)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

if __name__ == "__main__":
    faqs_text = get_faqs()
    question = "How do I reset my password?"
    prompt = f"Answer based on these FAQs:\n{faqs_text}\n\nQuestion: {question}"
    answer = ask_ai(prompt)
    print(answer)   # <-- must be alone on its linefrom transformers import AutoModelForCausalLM, AutoTokenizer
from fetch_faq import get_faqs
import torch

model_name = "mistralai/Mistral-7B-Instruct-v0.1"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float32,  # CPU works with float32
    device_map={"": "cpu"}      # Force CPU only
)

def ask_ai(prompt):
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=150)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

if __name__ == "__main__":
    faqs_text = get_faqs()
    question = "How do I reset my password?"
    prompt = f"Answer based on these FAQs:\n{faqs_text}\n\nQuestion: {question}"
    answer = ask_ai(prompt)
    print(answer)from transformers import AutoModelForCausalLM, AutoTokenizer
import torch
from fetch_faq import get_faqs

model_name = "mistralai/Mistral-7B-Instruct-v0.1"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(
    model_name, device_map="auto", torch_dtype=torch.float16
)

def ask_ai(prompt):
    inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
    outputs = model.generate(**inputs, max_new_tokens=150)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

if __name__ == "__main__":
    faqs_text = get_faqs()
    question = "How do I reset my password?"
    prompt = f"Answer based on these FAQs:\n{faqs_text}\n\nQuestion: {question}"
    answer = ask_ai(prompt)
    print(answer)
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
    prompt = f"Answer based on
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
