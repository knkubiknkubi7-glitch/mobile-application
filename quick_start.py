"""
Quick Start Demo - Autonomous Research Agent
This script helps you get started quickly.
"""

import os
import sys
from pathlib import Path

def print_banner():
    print("\n" + "="*80)
    print(" "*20 + "AUTONOMOUS RESEARCH AGENT")
    print("="*80 + "\n")

def check_env_file():
    """Check if .env file exists and has API keys."""
    env_file = Path(".env")
    
    if not env_file.exists():
        print("[ERROR] .env file not found")
        return False
    
    # Read .env file
    env_content = env_file.read_text()
    
    # Check for API keys
    has_openai = "OPENAI_API_KEY=sk-" in env_content
    has_anthropic = "ANTHROPIC_API_KEY=sk-ant-" in env_content
    has_google = "GOOGLE_API_KEY=" in env_content and "your_google_api_key_here" not in env_content
    
    print("API Key Status:")
    print(f"  OpenAI (GPT-4):     {'[OK]' if has_openai else '[NO]'}")
    print(f"  Anthropic (Claude): {'[OK]' if has_anthropic else '[NO]'}")
    print(f"  Google (Gemini):    {'[OK]' if has_google else '[NO']'}")
    
    return has_openai or has_anthropic or has_google

def show_setup_instructions():
    """Show how to get API keys."""
    print("\n" + "="*80)
    print("SETUP REQUIRED - You need at least one AI API key")
    print("="*80)
    print("\nChoose one of these options:\n")
    
    print("1. OpenAI (GPT-4) - Recommended")
    print("   • Visit: https://platform.openai.com/api-keys")
    print("   • Sign up and create an API key")
    print("   • Add to .env file: OPENAI_API_KEY=sk-your-key-here")
    
    print("\n2. Anthropic (Claude)")
    print("   • Visit: https://console.anthropic.com/")
    print("   • Get an API key")
    print("   • Add to .env file: ANTHROPIC_API_KEY=sk-ant-your-key-here")
    
    print("\n3. Google AI (Gemini)")
    print("   • Visit: https://makersuite.google.com/app/apikey")
    print("   • Create an API key")
    print("   • Add to .env file: GOOGLE_API_KEY=your-key-here")
    
    print("\n" + "="*80)
    print("After adding your API key:")
    print("  1. Save the .env file")
    print("  2. Run: python quick_start.py")
    print("="*80 + "\n")

def test_basic_import():
    """Test if basic modules can be imported."""
    print("\nTesting installation...")
    
    try:
        import openai
        print("[OK] openai package installed")
    except ImportError:
        print("[ERROR] openai package not installed")
        print("  Run: pip install openai")
        return False
    
    try:
        from dotenv import load_dotenv
        print("[OK] python-dotenv installed")
    except ImportError:
        print("[ERROR] python-dotenv not installed")
        print("  Run: pip install python-dotenv")
        return False
    
    return True

def run_simple_demo():
    """Run a simple demo without the full agent."""
    print("\n" + "="*80)
    print("RUNNING SIMPLE DEMO")
    print("="*80 + "\n")
    
    try:
        from dotenv import load_dotenv
        import openai
        
        load_dotenv()
        api_key = os.getenv("OPENAI_API_KEY")
        
        if not api_key or api_key.startswith("your_"):
            print("[ERROR] Please add your OpenAI API key to the .env file")
            return
        
        # Simple OpenAI test
        client = openai.OpenAI(api_key=api_key)
        
        print("Testing OpenAI connection...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Say 'Hello! The autonomous research agent is working!' in one sentence."}
            ],
            max_tokens=50
        )
        
        print("\n[OK] Success! AI Response:")
        print(response.choices[0].message.content)
        
        print("\n" + "="*80)
        print("NEXT STEPS:")
        print("="*80)
        print("\n1. Install all dependencies:")
        print("   pip install -r requirements.txt")
        print("\n2. Run the interactive agent:")
        print("   python examples/interactive_agent.py")
        print("\n3. Or try other examples:")
        print("   python examples/basic_research.py")
        print("   python api_server.py")
        print("\n" + "="*80 + "\n")
        
    except Exception as e:
        print(f"\n[ERROR] Error: {e}")
        print("\nMake sure you:")
        print("1. Added your API key to .env")
        print("2. Installed: pip install openai python-dotenv")

def main():
    """Main entry point."""
    print_banner()
    
    # Check if .env exists and has keys
    has_api_key = check_env_file()
    
    if not has_api_key:
        show_setup_instructions()
        return
    
    # Check installation
    if not test_basic_import():
        print("\nPlease install missing packages:")
        print("  pip install openai python-dotenv")
        return
    
    # Run demo
    run_simple_demo()

if __name__ == "__main__":
    main()
