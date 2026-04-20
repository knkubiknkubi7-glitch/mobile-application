"""Test the new report format with emoji headers"""

from src.agent import AutonomousResearchAgent

# Initialize agent
print("[INFO] Initializing agent...")
agent = AutonomousResearchAgent(verbose=False)

# Test query
query = "What are autonomous research agents?"
print(f"[INFO] Testing query: {query}\n")

# Run research
result = agent.research(
    query=query,
    max_iterations=5,
    include_citations=True,
    search_depth="balanced"
)

# Display report
if result.success:
    print("\n" + "="*80)
    print("NEW FORMAT RESEARCH REPORT")
    print("="*80)
    print(result.report)
    print("="*80)
else:
    print(f"[ERROR] {result.error_message}")
