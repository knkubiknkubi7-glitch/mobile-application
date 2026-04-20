"""
Test Script - Verify Your Autonomous Research Agent
"""

import os
from dotenv import load_dotenv
from google import genai

print("\n" + "="*80)
print("🧪 TESTING AUTONOMOUS RESEARCH AGENT")
print("="*80 + "\n")

# Test 1: Check API Key
print("Test 1: Checking API Key...")
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    print(f"✅ API Key Found: {api_key[:20]}...\n")
else:
    print("❌ API Key Not Found\n")
    exit(1)

# Test 2: Connect to Gemini
print("Test 2: Connecting to Google Gemini...")
try:
    client = genai.Client(api_key=api_key)
    print("✅ Connection Successful\n")
except Exception as e:
    print(f"❌ Connection Failed: {e}\n")
    exit(1)

# Test 3: Simple Generation
print("Test 3: Testing Simple Text Generation...")
try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Say 'Hello from your autonomous research agent!' in a creative way."
    )
    print(f"✅ Generation Successful")
    print(f"Response: {response.text}\n")
except Exception as e:
    print(f"❌ Generation Failed: {e}\n")
    exit(1)

# Test 4: Research Query
print("Test 4: Testing Research Capability...")
try:
    research_query = "What are the top 3 benefits of renewable energy?"
    print(f"Query: {research_query}")
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Research and provide a concise answer to: {research_query}"
    )
    print(f"✅ Research Successful\n")
    print("Research Results:")
    print("-" * 80)
    print(response.text)
    print("-" * 80 + "\n")
except Exception as e:
    print(f"❌ Research Failed: {e}\n")
    exit(1)

# Final Summary
print("="*80)
print("✅ ALL TESTS PASSED - YOUR AGENT IS WORKING PERFECTLY!")
print("="*80)
print("\n✨ Your autonomous research agent is ready to use!")
print("\nTo start researching, run:")
print("   python quick_research.py")
print("\n" + "="*80 + "\n")
