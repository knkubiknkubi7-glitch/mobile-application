"""Direct test of Google Model - no dependency chain"""

import os
from dotenv import load_dotenv
load_dotenv()

# Direct import to avoid loading all dependencies
import sys
from typing import List, Dict, Any, Optional
from google import genai

print("\n" + "="*80)
print("TESTING GOOGLE GEMINI MODEL")
print("="*80 + "\n")

try:
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("✗ No API key found in .env file")
        sys.exit(1)
    
    print(f"API Key: {api_key[:20]}...")
    print("\nInitializing client...")
    
    client = genai.Client(api_key=api_key)
    model_name = "gemini-2.5-flash"
    
    print(f"Model: {model_name}\n")
    print("Generating response...")
    
    response = client.models.generate_content(
        model=model_name,
        contents="Explain what an autonomous research agent is in 2 sentences."
    )
    
    print("\n" + "="*80)
    print("✓ SUCCESS! GOOGLE GEMINI IS WORKING!")
    print("="*80)
    print(f"\nResponse:\n{response.text}\n")
    
    print("="*80)
    print("YOUR RESEARCH AGENT IS READY TO USE!")
    print("="*80)
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
