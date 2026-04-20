"""Test updated Google Model class"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv()

from src.models.google_model import GoogleAIModel

print("\n" + "="*80)
print("TESTING UPDATED GOOGLE MODEL CLASS")
print("="*80 + "\n")

try:
    # Initialize model
    print("Initializing model...")
    model = GoogleAIModel(model_name="gemini-2.5-flash")
    print("✓ Model initialized!\n")
    
    # Test basic generation
    print("Testing generation...")
    response = model.generate(
        prompt="Explain what an autonomous research agent is in 2 sentences.",
        temperature=0.7,
        max_tokens=100
    )
    
    print("\n✓ SUCCESS!")
    print(f"Response: {response}\n")
    
    print("="*80)
    print("GOOGLE GEMINI IS WORKING!")
    print("="*80)
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
