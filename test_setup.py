"""Test if the project is set up correctly"""

from dotenv import load_dotenv
load_dotenv()

try:
    from src.agent import AutonomousResearchAgent
    print('✓ AutonomousResearchAgent imported successfully')
    
    agent = AutonomousResearchAgent(verbose=False)
    print('✓ AutonomousResearchAgent initialized successfully')
    print(f'✓ Model: {agent.model_manager.current_model}')
    print(f'✓ Tools registered: {len(agent.tool_registry.tools)}')
    print('\n✅ Project is working correctly!')
    print('\n📝 Next steps:')
    print('  - Run: python examples/basic_research.py')
    print('  - Or start the web server: python api_server.py')
    
except Exception as e:
    print(f'❌ Error: {e}')
    import traceback
    traceback.print_exc()
