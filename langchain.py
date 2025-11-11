import json
from langchain_ollama import OllamaLLM

# Load the local model (phi3, mistral, llama3, etc.)
llm = OllamaLLM(model="phi3")  # change model name if needed

api_spec = input("Paste API JSON:\n")
api_json = json.loads(api_spec)

prompt = f"""
Create 3 styles of documentation for the following API:

API:
{json.dumps(api_json, indent=2)}

1) Beginner-Friendly Explanation (simple words, real-life analogy)
2) Backend Developer Guide (request/response flow, integration steps)
3) Security Expert Perspective (auth flows, risks, attack surfaces)

Deliver output in clean sections with headers.
"""

output = llm.invoke(prompt)

print("\n\n===== GENERATED DOCUMENTATION =====\n")
print(output)
