"""
Comparison Guide: Best AI Model for Autonomous Research Agent
"""

print("\n" + "="*80)
print("WHICH AI MODEL IS BEST FOR YOUR RESEARCH AGENT?")
print("="*80)

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                          RECOMMENDED: OPENAI GPT                           ║
╚════════════════════════════════════════════════════════════════════════════╝

🥇 BEST CHOICE: OpenAI GPT-3.5-Turbo or GPT-4
   ✓ $5 FREE credits when you sign up (no credit card needed)
   ✓ Best for autonomous agents (excellent function calling)
   ✓ Fast responses
   ✓ Best documentation and community support
   ✓ Works perfectly with this research agent
   
   Cost: 
   • FREE $5 credits = ~1.5 million tokens = a LOT of research!
   • GPT-3.5-Turbo: $0.50 per 1M input tokens (very cheap)
   • GPT-4: $10 per 1M input tokens (best quality)
   
   Get it: https://platform.openai.com/signup
   
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🥈 SECOND CHOICE: Anthropic Claude-3

   ✓ Most intelligent responses (best for complex research)
   ✓ More cautious and detailed
   ✓ Excellent at analysis and writing
   ✗ NO free tier - requires payment upfront
   ✗ More expensive than GPT-3.5
   
   Cost: ~$3 per 1M tokens
   Your key has: $0 credits (need to add funds)
   
   Get credits: https://console.anthropic.com/settings/billing

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🥉 THIRD CHOICE: Google Gemini

   ✓ Completely FREE (generous quota)
   ✓ Good for general research
   ✗ Function calling not as mature
   ✗ Sometimes less reliable for complex tasks
   
   Cost: FREE up to 60 requests/minute!
   
   Get it: https://makersuite.google.com/app/apikey

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🆓 100% FREE OPTION: Hugging Face (requires code changes)

   ✓ Completely free
   ✗ Slower responses
   ✗ Requires significant modifications to this code
   ✗ Less capable for autonomous tasks

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

print("\n" + "="*80)
print("💡 MY RECOMMENDATION FOR YOU:")
print("="*80)

print("""
1. START WITH: OpenAI GPT-3.5-Turbo
   • Get $5 free credits (no payment needed initially)
   • Perfect for this research agent
   • Fast and reliable
   • Best function calling (crucial for tools)
   
2. UPGRADE TO: GPT-4 (when you need best quality)
   • Same account, just change model name
   • Better reasoning and research
   
3. FALLBACK: Google Gemini (if OpenAI quota exhausted)
   • Truly unlimited free tier
   • Good for basic research tasks

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

COMPARISON FOR THIS PROJECT:

Feature                    OpenAI    Claude    Gemini
────────────────────────────────────────────────────
Free Tier                  ✓ $5      ✗ None    ✓ Yes
Function Calling           ⭐⭐⭐⭐⭐    ⭐⭐⭐⭐     ⭐⭐⭐
Research Quality           ⭐⭐⭐⭐     ⭐⭐⭐⭐⭐    ⭐⭐⭐
Speed                      ⭐⭐⭐⭐⭐    ⭐⭐⭐⭐     ⭐⭐⭐
Cost (after free)          $        $$$       FREE
Agent Compatibility        ⭐⭐⭐⭐⭐    ⭐⭐⭐⭐⭐    ⭐⭐⭐⭐
Documentation              ⭐⭐⭐⭐⭐    ⭐⭐⭐⭐     ⭐⭐⭐

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")

print("\n" + "="*80)
print("QUICK START GUIDE:")
print("="*80)

print("""
OPTION A: Get OpenAI (RECOMMENDED - 5 mins setup)
──────────────────────────────────────────────────
1. Visit: https://platform.openai.com/signup
2. Sign up (email + phone verification)
3. Go to: https://platform.openai.com/api-keys
4. Click "Create new secret key"
5. Copy the key
6. Paste it in .env file: OPENAI_API_KEY=sk-your-key
7. Run: python test_openai.py

OPTION B: Get Google Gemini (100% FREE - 3 mins setup)
───────────────────────────────────────────────────────
1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with Google
3. Click "Get API Key"
4. Copy the key
5. Paste it in .env file: GOOGLE_API_KEY=your-key
6. Change DEFAULT_MODEL=gemini-pro in .env
7. Run: python test_gemini.py (I'll create this)
""")

print("\n" + "="*80 + "\n")

choice = input("Which would you like to set up? (openai/gemini/both): ").lower()

if 'openai' in choice or 'both' in choice:
    import webbrowser
    print("\n✓ Opening OpenAI signup page...")
    webbrowser.open("https://platform.openai.com/signup")
    
if 'gemini' in choice or 'both' in choice:
    import webbrowser
    print("\n✓ Opening Google AI Studio...")
    webbrowser.open("https://makersuite.google.com/app/apikey")

print("\nAfter getting your key:")
print("1. Edit the .env file (already open in Notepad)")
print("2. Add your API key")
print("3. Run: python test_openai.py  OR  python test_gemini.py")
print("\n")
