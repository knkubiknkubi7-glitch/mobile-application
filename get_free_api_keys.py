"""
Free API Key Setup Guide
Get started with FREE AI API keys!
"""

import webbrowser
import time

def print_banner():
    print("\n" + "="*80)
    print(" "*25 + "FREE AI API SETUP")
    print("="*80 + "\n")

def openai_free_setup():
    """Guide for OpenAI free credits."""
    print("=" * 80)
    print("OPTION 1: OpenAI - $5 FREE Credits (RECOMMENDED)")
    print("=" * 80)
    print("\n✨ Best option - Get $5 in free credits to start!\n")
    print("Steps:")
    print("1. Go to: https://platform.openai.com/signup")
    print("2. Sign up with your email (or Google/Microsoft account)")
    print("3. Verify your phone number")
    print("4. Go to: https://platform.openai.com/api-keys")
    print("5. Click 'Create new secret key'")
    print("6. Copy the key (starts with sk-)")
    print("7. Paste it in your .env file as: OPENAI_API_KEY=sk-...")
    print("\n💰 You get $5 free credits = ~10,000 AI requests!")
    print("="*80 + "\n")
    
    open_browser = input("Open OpenAI signup page now? (y/n): ").lower()
    if open_browser == 'y':
        print("Opening browser...")
        webbrowser.open("https://platform.openai.com/signup")
        time.sleep(2)
        webbrowser.open("https://platform.openai.com/api-keys")

def google_free_setup():
    """Guide for Google Gemini free tier."""
    print("=" * 80)
    print("OPTION 2: Google Gemini - COMPLETELY FREE")
    print("=" * 80)
    print("\n🆓 100% Free - No credit card needed!\n")
    print("Steps:")
    print("1. Go to: https://makersuite.google.com/app/apikey")
    print("2. Sign in with your Google account")
    print("3. Click 'Create API Key'")
    print("4. Copy the API key")
    print("5. Paste it in your .env file as: GOOGLE_API_KEY=...")
    print("\n✅ Free tier includes:")
    print("   • 60 requests per minute")
    print("   • 1500 requests per day")
    print("   • Completely free forever!")
    print("="*80 + "\n")
    
    open_browser = input("Open Google AI Studio now? (y/n): ").lower()
    if open_browser == 'y':
        print("Opening browser...")
        webbrowser.open("https://makersuite.google.com/app/apikey")

def groq_free_setup():
    """Guide for Groq free tier."""
    print("=" * 80)
    print("OPTION 3: Groq - FREE & SUPER FAST")
    print("=" * 80)
    print("\n⚡ Free and incredibly fast!\n")
    print("Steps:")
    print("1. Go to: https://console.groq.com/")
    print("2. Sign up with Google/GitHub")
    print("3. Go to API Keys section")
    print("4. Create new API key")
    print("5. Copy the key")
    print("\n✅ Free tier includes:")
    print("   • 14,400 requests per day")
    print("   • Very fast responses")
    print("   • Multiple models available")
    print("="*80 + "\n")
    
    open_browser = input("Open Groq console now? (y/n): ").lower()
    if open_browser == 'y':
        print("Opening browser...")
        webbrowser.open("https://console.groq.com/")

def huggingface_free_setup():
    """Guide for HuggingFace free tier."""
    print("=" * 80)
    print("OPTION 4: HuggingFace - FREE & OPEN SOURCE")
    print("=" * 80)
    print("\n🤗 Completely free, open-source models!\n")
    print("Steps:")
    print("1. Go to: https://huggingface.co/join")
    print("2. Sign up (free)")
    print("3. Go to: https://huggingface.co/settings/tokens")
    print("4. Create new token")
    print("5. Copy the token")
    print("\n✅ Free forever with open-source models!")
    print("="*80 + "\n")
    
    open_browser = input("Open HuggingFace now? (y/n): ").lower()
    if open_browser == 'y':
        print("Opening browser...")
        webbrowser.open("https://huggingface.co/join")

def show_comparison():
    """Show comparison of free options."""
    print("\n" + "="*80)
    print("COMPARISON OF FREE OPTIONS")
    print("="*80)
    print("""
┌──────────────┬─────────────┬────────────┬──────────────┬─────────────┐
│ Provider     │ Cost        │ Signup     │ Daily Limit  │ Best For    │
├──────────────┼─────────────┼────────────┼──────────────┼─────────────┤
│ OpenAI       │ $5 FREE     │ Easy       │ ~10K calls   │ Best quality│
│ Google       │ FREE        │ Very Easy  │ 1,500/day    │ RECOMMENDED │
│ Groq         │ FREE        │ Easy       │ 14,400/day   │ Speed       │
│ HuggingFace  │ FREE        │ Easy       │ Unlimited    │ Open Source │
└──────────────┴─────────────┴────────────┴──────────────┴─────────────┘

✨ RECOMMENDATION: Start with Google Gemini (100% free, no credit card!)
""")
    print("="*80 + "\n")

def main():
    """Main menu."""
    print_banner()
    show_comparison()
    
    print("Which free option do you want to set up?\n")
    print("1. 🌟 OpenAI ($5 FREE credits)")
    print("2. 🆓 Google Gemini (100% FREE - RECOMMENDED)")
    print("3. ⚡ Groq (FREE & Fast)")
    print("4. 🤗 HuggingFace (FREE & Open Source)")
    print("5. 👀 Show all options")
    print("0. Exit\n")
    
    choice = input("Enter your choice (1-5): ").strip()
    
    if choice == "1":
        openai_free_setup()
    elif choice == "2":
        google_free_setup()
    elif choice == "3":
        groq_free_setup()
    elif choice == "4":
        huggingface_free_setup()
    elif choice == "5":
        print("\n")
        openai_free_setup()
        google_free_setup()
        groq_free_setup()
        huggingface_free_setup()
    elif choice == "0":
        print("Goodbye!")
        return
    else:
        print("Invalid choice!")
        return
    
    print("\n" + "="*80)
    print("NEXT STEPS:")
    print("="*80)
    print("\n1. After getting your API key, open the .env file:")
    print("   notepad .env")
    print("\n2. Add your key to the appropriate line:")
    print("   OPENAI_API_KEY=sk-your-key-here")
    print("   or")
    print("   GOOGLE_API_KEY=your-key-here")
    print("\n3. Save the file and run:")
    print("   python quick_start.py")
    print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    main()
