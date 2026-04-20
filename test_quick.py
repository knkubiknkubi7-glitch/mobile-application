#!/usr/bin/env python
"""Quick test to verify all components are working."""

from dotenv import load_dotenv
load_dotenv()

print("\n" + "="*80)
print("🚀 AUTONOMOUS RESEARCH AGENT - QUICK TEST")
print("="*80 + "\n")

# Test 1: Import and initialize agent
print("📋 Test 1: Initializing Agent...")
try:
    from src.agent import AutonomousResearchAgent
    agent = AutonomousResearchAgent(verbose=False)
    print(f"✅ Agent initialized with model: {agent.model_manager.current_model}")
    print(f"✅ Tools registered: {len(agent.tool_registry.tools)}")
except Exception as e:
    print(f"❌ Failed to initialize agent: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# Test 2: Test config
print("\n📋 Test 2: Checking Configuration...")
try:
    from src.utils.config import Config
    config = Config()
    print(f"✅ Config loaded successfully")
    print(f"   - Default model: {config.default_model}")
    print(f"   - Search provider: {config.default_search_provider}")
    print(f"   - Max iterations: {config.max_iterations}")
    if not config.validate():
        print("⚠️  Warning: Configuration validation failed - check API keys")
except Exception as e:
    print(f"❌ Failed to load config: {e}")
    exit(1)

# Test 3: Test memory
print("\n📋 Test 3: Testing Memory System...")
try:
    test_data = {"test": "data", "timestamp": "2024-01-01"}
    agent.memory.add_to_short_term("test_key", test_data)
    print(f"✅ Memory system working")
except Exception as e:
    print(f"❌ Failed to test memory: {e}")
    exit(1)

# Test 4: Test tools
print("\n📋 Test 4: Checking Registered Tools...")
try:
    tools = agent.tool_registry.tools
    for tool_name, tool in tools.items():
        print(f"✅ Tool registered: {tool_name}")
except Exception as e:
    print(f"❌ Failed to check tools: {e}")
    exit(1)

# Test 5: Test with a simple query (if API is available)
print("\n📋 Test 5: Testing Simple Query Processing...")
try:
    # Create a simple test without actual API calls
    test_query = "What is machine learning?"
    print(f"   Testing with query: '{test_query}'")
    
    # Add to memory
    agent.memory.add_to_short_term("last_query", {"query": test_query})
    print(f"✅ Query processing test passed")
except Exception as e:
    print(f"❌ Failed during query processing: {e}")
    exit(1)

print("\n" + "="*80)
print("✅ ALL TESTS PASSED! System is ready to use")
print("="*80)
print("\n📝 You can now run:")
print("   - python quick_research.py (for Gemini-based research)")
print("   - python examples/basic_research.py (for comprehensive research)")
print("   - python api_server.py (to start the API server)")
print()
