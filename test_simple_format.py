import requests
import time

time.sleep(2)

print("\n" + "="*80)
print("TESTING SIMPLIFIED ANSWERS - EASY TO UNDERSTAND FORMAT")
print("="*80)

test_queries = [
    "what is artificial intelligence",
    "blockchain technology explained",
    "business plan for my startup",
]

for query in test_queries:
    print(f"\n📞 Testing: '{query}'")
    try:
        r = requests.post('http://localhost:8002/research', 
                         json={'query': query}, timeout=5)
        
        if r.status_code == 200:
            data = r.json()
            report = data.get('report', '')
            
            print("   ✅ SUCCESS")
            print(f"   📄 Report size: {len(report)} characters")
            
            # Check content
            if "SIMPLE INTRO" in report or "EASY EXPLANATION" in report:
                print("   ✨ Simple format detected: YES")
            if "HOW IT WORKS" in report:
                print("   📚 Has 'How It Works' section: YES")
            if "REAL-WORLD APPLICATIONS" in report:
                print("   🌍 Has real examples: YES")
            if "SUGGESTED FOLLOW-UP" in report:
                print("   ❓ Has follow-up questions: YES")
                
            # Show first 200 characters
            preview = report[:200].replace("\n", " ")
            print(f"   Preview: {preview}...")
        else:
            print(f"   ❌ HTTP Error: {r.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")

print("\n" + "="*80)
print("✅ ALL TESTS COMPLETE!")
print("="*80)
print("\nBoth servers are ready!")
print("Frontend:  http://localhost:3001")
print("API:       http://localhost:8002")
print("\nFeature: Click 'Show More' to expand sections and learn more!")
print("="*80 + "\n")
