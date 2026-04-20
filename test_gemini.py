"""Test Google Gemini API and run the research agent"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("\n" + "="*80)
print(" "*20 + "TESTING GOOGLE GEMINI")
print("="*80 + "\n")

try:
    import google.generativeai as genai
    
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key or api_key.startswith("your_"):
        print("✗ No valid Google API key found in .env file")
        print("\nTo get a FREE Gemini API key:")
        print("1. Visit: https://makersuite.google.com/app/apikey")
        print("2. Sign in with Google account")
        print("3. Click 'Get API Key'")
        print("4. Copy the key and add to .env file")
        exit(1)
    
    print("Testing Google Gemini API connection...")
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    response = model.generate_content(
        "Say 'Hello! The autonomous research agent with Gemini is working!' in one sentence."
    )
    
    print("\n✓ Success! Gemini Response:")
    print(response.text)
    
    print("\n" + "="*80)
    print("YOUR RESEARCH AGENT IS READY WITH GOOGLE GEMINI!")
    print("="*80)
    
    print("\n🚀 Try these commands:\n")
    print("1. Interactive Research Agent:")
    print("   python examples/interactive_agent.py")
    
    print("\n2. Quick Research:")
    print("   python examples/basic_research.py")
    
    print("\n3. API Server:")
    print("   python api_server.py")
    
    print("\n" + "="*80)
    print("NOTE: Gemini is 100% FREE with generous limits!")
    print("You can make ~60 requests per minute for FREE forever!")
    print("="*80 + "\n")
    
    # Ask if they want to run interactive mode
    response = input("Do you want to start the interactive agent now? (y/n): ")
    
    if response.lower() == 'y':
        print("\nStarting interactive agent...\n")
        import subprocess
        subprocess.run(["python", "examples/interactive_agent.py"])
    
except ImportError:
    print("✗ google-generativeai package not installed")
    print("\nInstalling...")
    import subprocess
    subprocess.run(["pip", "install", "google-generativeai"])
    print("\n✓ Done! Run: python test_gemini.py")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    print("\nPlease check:")
    print("1. Your API key is correct")
    print("2. You have internet connection")
    print("3. Your Google account has API access enabled")
    print("\nTo get a FREE Gemini API key:")
    print("   Visit: https://makersuite.google.com/app/apikey")
