"""List available Gemini models"""

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

print("\n" + "="*80)
print("CHECKING AVAILABLE GEMINI MODELS")
print("="*80 + "\n")

try:
    from google import genai
    
    client = genai.Client(api_key=api_key)
    
    print("Fetching available models...\n")
    
    models = client.models.list()
    
    print("Available models:")
    for model in models:
        print(f"  • {model.name}")
    
    print("\n✓ Found models!")
    print("\nLet's test with the first available model...\n")
    
    # Try the first model generate_content
    if models:
        test_model = models[0].name.split('/')[-1]
        print(f"Testing with model: {test_model}")
        
        response = client.models.generate_content(
            model=test_model,
            contents='Say "Hello from Gemini!" in one sentence.'
        )
        
        print("\n✓ SUCCESS!")
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"Error: {e}")
    print("\nNote: Your API key may need to be verified.")
    print("Visit: https://aistudio.google.com/")
