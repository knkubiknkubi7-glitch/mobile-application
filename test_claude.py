"""Test Claude API and run the research agent"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("\n" + "="*80)
print(" "*20 + "TESTING ANTHROPIC CLAUDE")
print("="*80 + "\n")

try:
    from anthropic import Anthropic
    
    api_key = os.getenv("ANTHROPIC_API_KEY")
    
    if not api_key:
        print("✗ No API key found")
        exit(1)
    
    print("Testing Claude API connection...")
    
    client = Anthropic(api_key=api_key)
    
    message = client.messages.create(
        model="claude-3-sonnet-20240229",
        max_tokens=100,
        messages=[
            {"role": "user", "content": "Say 'Hello! The autonomous research agent with Claude is working!' in one sentence."}
        ]
    )
    
    print("\n✓ Success! Claude Response:")
    print(message.content[0].text)
    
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
    print("✗ anthropic package not installed")
    print("\nInstalling required packages...")
    import subprocess
    subprocess.run(["pip", "install", "anthropic", "python-dotenv"])
    print("\n✓ Done! Run this script again: python test_claude.py")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    print("\nPlease check:")
    print("1. Your API key is correct")
    print("2. You have internet connection")
    print("3. Your Anthropic account has credits")
