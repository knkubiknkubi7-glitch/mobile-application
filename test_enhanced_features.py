import requests
import json
import time

time.sleep(2)

print("=" * 80)
print("TESTING UPDATED API WITH NEW FEATURES")
print("=" * 80)

test_cases = [
    ("artificial intelligence", "Regular research query"),
    ("business plan for startup", "Business plan query"),
    ("roadmap for growth", "Roadmap query"),
]

for query, description in test_cases:
    print(f"\n📝 {description}: '{query}'")
    try:
        r = requests.post('http://localhost:8002/research', 
                         json={'query': query})
        
        if r.status_code == 200:
            data = r.json()
            print(f"   ✓ Status: SUCCESS")
            print(f"   ✓ Report length: {len(data.get('report', ''))} chars")
            
            # Check if it's a business plan
            if 'ROADMAP' in data.get('report', '').upper():
                print(f"   ✓ Business Plan Format: DETECTED")
            
            print(f"   ✓ Stages: {len(data.get('stages', []))} items")
            print(f"   ✓ Has final_output: {bool(data.get('final_output'))}")
        else:
            print(f"   ✗ HTTP {r.status_code}")
    except Exception as e:
        print(f"   ✗ Error: {str(e)}")

print("\n" + "=" * 80)
print("TEST COMPLETE!")
print("=" * 80)
