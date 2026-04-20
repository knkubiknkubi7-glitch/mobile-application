"""
Test the new 6-stage autonomous research agent
"""

from agent_core import AutonomousResearchAgent

print("\n" + "="*80)
print("🤖 TESTING 6-STAGE AUTONOMOUS RESEARCH AGENT")
print("="*80 + "\n")

# Create agent
agent = AutonomousResearchAgent()

# Show architecture
print(agent.get_architecture_overview())
print("\n" + "="*80)
print("RUNNING TEST RESEARCH")
print("="*80 + "\n")

# Test query
query = "What is quantum computing and why is it important?"
print(f"Query: {query}\n")

# Execute research
results = agent.research(query)

# Display stages
for i, stage in enumerate(results['stages'], 1):
    print(f"\n{'='*80}")
    print(f"{stage['stage']}")
    print(f"Status: {stage['status']}")
    print(f"{'='*80}")
    
    # Show first 200 chars of each stage output
    for key, value in stage.items():
        if key not in ['stage', 'status'] and value:
            print(f"\n{key.upper()}:")
            print(value[:300] + "..." if len(value) > 300 else value)

print("\n" + "="*80)
print("FINAL OUTPUT")
print("="*80 + "\n")
print(results['final_output'])

print("\n" + "="*80)
print("✅ TEST COMPLETE!")
print("="*80 + "\n")
