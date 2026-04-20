"""
Quick Start - Your First Research Query!

This script demonstrates how to use your autonomous research agent
with Google Gemini to conduct research.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Simple version using direct API call (no complex dependencies)
from google import genai

print("\n" + "="*80)
print("[*] AUTONOMOUS RESEARCH AGENT - QUICK START")
print("="*80 + "\n")

def research_with_gemini(query: str):
    """Simple research using Gemini."""
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("[ERROR] Error: No GOOGLE_API_KEY found in .env file")
        return
    
    client = genai.Client(api_key=api_key)
    model = "gemini-2.5-flash"
    
    print(f"[INFO] Research Query: {query}\n")
    print("[INFO] Researching...\n")
    
    # Create research prompt
    research_prompt = f"""You are an autonomous research agent. Research the following topic and provide:
1. A comprehensive overview
2. Key facts and findings
3. Important insights
4. Relevant statistics or data if applicable

Topic: {query}

Provide a well-structured, informative response."""

    try:
        response = client.models.generate_content(
            model=model,
            contents=research_prompt,
            config={'temperature': 0.7, 'max_output_tokens': 2048}
        )
        
        print("="*80)
        print("[*] RESEARCH RESULTS")
        print("="*80 + "\n")
        print(response.text)
        print("\n" + "="*80)
        print("[OK] Research completed successfully!")
        print("="*80 + "\n")
        
    except Exception as e:
        print(f"[ERROR] Error during research: {e}")


if __name__ == "__main__":
    # Example research queries
    print("Choose a research topic:")
    print("1. Latest developments in artificial intelligence")
    print("2. Climate change impacts and solutions")
    print("3. Quantum computing breakthroughs")
    print("4. Custom query\n")
    
    choice = input("Enter your choice (1-4): ").strip()
    
    queries = {
        "1": "Latest developments in artificial intelligence and machine learning in 2024-2025",
        "2": "Current climate change impacts and potential solutions",
        "3": "Recent breakthroughs in quantum computing technology",
    }
    
    if choice in queries:
        query = queries[choice]
    elif choice == "4":
        query = input("\nEnter your custom research query: ").strip()
    else:
        print("Invalid choice. Using default query.")
        query = "What are the most important technological trends in 2025?"
    
    print()
    research_with_gemini(query)
    
    # Ask if user wants to do another search
    print("\nWant to research something else? (y/n): ", end="")
    if input().lower() == 'y':
        query = input("Enter your research query: ").strip()
        if query:
            print()
            research_with_gemini(query)
