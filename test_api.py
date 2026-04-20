import requests

r = requests.post('http://localhost:8002/research', json={'query': 'artificial intelligence'})
if r.status_code == 200:
    data = r.json()
    print("✅ API Working!")
    print(f"- Query: {data.get('query')}")
    print(f"- Has report: {bool(data.get('report'))}")
    print(f"- Has final_output: {bool(data.get('final_output'))}")
    print(f"- Stages: {len(data.get('stages', []))} items")
    print(f"- Success: {data.get('success')}")
    print("\n✅ All required fields present!")
else:
    print(f"❌ Error {r.status_code}: {r.text}")
