"""
Instructions to get FREE OpenAI credits
"""

print("\n" + "="*80)
print("HOW TO GET FREE OPENAI API KEY ($5 FREE CREDITS)")
print("="*80)

print("""
STEP 1: Sign Up
   • Go to: https://platform.openai.com/signup
   • Create account (free)
   • You get $5 in free credits!

STEP 2: Get Your API Key
   • Visit: https://platform.openai.com/api-keys
   • Click "Create new secret key"
   • Copy the key (starts with sk-proj- or sk-)

STEP 3: Add to Your Project
   • Open the file: .env
   • Find the line: OPENAI_API_KEY=your_openai_api_key_here
   • Replace with: OPENAI_API_KEY=sk-your-actual-key
   • Also change: DEFAULT_MODEL=gpt-3.5-turbo
   • Save the file

STEP 4: Test It
   • Run: python test_openai.py
   
That's it! Your agent will work with GPT-3.5 or GPT-4!
""")

print("="*80)

response = input("\nDo you want me to open the signup page? (y/n): ")
if response.lower() == 'y':
    import webbrowser
    webbrowser.open("https://platform.openai.com/signup")
    print("\n✓ Opening OpenAI signup page in your browser...")
    print("\nAfter getting your key, edit the .env file and run: python test_openai.py")

print("\n")
