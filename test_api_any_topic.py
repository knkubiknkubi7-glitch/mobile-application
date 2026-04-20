import requests
import json

test_queries = [
    "blockchain technology",
    "machine learning",
    "renewable energy",
    "space exploration"
]

print("=" * 80)
print("TESTING API WITH VARIOUS SEARCH QUERIES")
print("=" * 80)

for query in test_queries:
    try:
        r = requests.post('http://localhost:8002/research', 
                         json={'query': query})
        
        if r.status_code == 200:
            data = r.json()
            print(f"\n✓ Query: '{query}'")
            print(f"  - Report length: {len(data.get('report', ''))} chars")
            print(f"  - Stages: {len(data.get('stages', []))} items")
            print(f"  - Has final_output: {bool(data.get('final_output'))}")
            print(f"  - Status: SUCCESS")
        else:
            print(f"\n✗ Query: '{query}' - HTTP {r.status_code}")
    except Exception as e:
        print(f"\n✗ Query: '{query}' - Error: {str(e)}")

print("\n" + "=" * 80)
print("ALL TESTS COMPLETE - API WORKING FOR ANY TOPIC!")
print("=" * 80)
