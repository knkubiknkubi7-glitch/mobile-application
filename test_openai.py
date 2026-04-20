"""Test OpenAI API and run the research agent"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("\n" + "="*80)
print(" "*20 + "TESTING OPENAI GPT")
print("="*80 + "\n")

try:
    from openai import OpenAI
    
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key or api_key.startswith("your_"):
        print("✗ No valid OpenAI API key found in .env file")
        print("\nRun: python get_free_api.py")
        exit(1)
    
    print("Testing OpenAI API connection...")
    
    client = OpenAI(api_key=api_key)
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "Say 'Hello! The autonomous research agent is working!' in one sentence."}
        ],
        max_tokens=50
    )
    
    print("\n✓ Success! GPT Response:")
    print(response.choices[0].message.content)
    
    print("\n" + "="*80)
    print("YOUR RESEARCH AGENT IS READY!")
    print("="*80)
    
    print("\n🚀 Try these commands:\n")
    print("1. Interactive Research Agent:")
    print("   python examples/interactive_agent.py")
    
    print("\n2. Quick Research:")
    print("   python examples/basic_research.py")
    
    print("\n3. API Server:")
    print("   python api_server.py")
    
    print("\n" + "="*80 + "\n")
    
    # Ask if they want to run interactive mode
    response = input("Do you want to start the interactive agent now? (y/n): ")
    
    if response.lower() == 'y':
        print("\nStarting interactive agent...\n")
        import subprocess
        subprocess.run(["python", "examples/interactive_agent.py"])
    
except ImportError:
    print("✗ openai package not installed")
    print("\nInstalling...")
    import subprocess
    subprocess.run(["pip", "install", "openai"])
    print("\n✓ Done! Run: python test_openai.py")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    print("\nPlease check:")
    print("1. Your API key is correct (starts with sk-)")
    print("2. You have internet connection")
    print("3. Your OpenAI account has credits")
    print("\nTo get a FREE API key with $5 credits:")
    print("   python get_free_api.py")
