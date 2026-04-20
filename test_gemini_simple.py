"""Simple test for Google Gemini API"""

import os
from dotenv import load_dotenv

load_dotenv()

print("\n" + "="*80)
print(" "*25 + "GEMINI TEST")
print("="*80 + "\n")

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key or api_key.startswith("your_"):
    print("✗ No valid API key found")
    exit(1)

print("Testing Google Gemini...")
print(f"API Key: {api_key[:15]}...")

try:
    from google import genai
    from google.genai import types
    
    client = genai.Client(api_key=api_key)
    
    response = client.models.generate_content(
        model='gemini-2.0-flash-exp',
        contents='Say "Hello! The autonomous research agent is working!" in one sentence.'
    )
    
    print("\n✓ SUCCESS! Gemini Response:")
    print(response.text)
    
    print("\n" + "="*80)
    print("🎉 YOUR RESEARCH AGENT IS READY!")
    print("="*80)
    
    print("\n🚀 Run the interactive agent:")
    print("   python examples/interactive_agent.py")
    print("\n" + "="*80 + "\n")
    
    choice = input("Start interactive agent now? (y/n): ")
    if choice.lower() == 'y':
        import subprocess
        subprocess.run(["python", "examples/interactive_agent.py"])
        
except Exception as e:
    print(f"\n✗ Error: {e}")
    print("\nTroubleshooting:")
    print("1. Check your API key is correct")
    print("2. Make sure you have internet connection")
    print("3. Verify your Google AI Studio account: https://aistudio.google.com/")
