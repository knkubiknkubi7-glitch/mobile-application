"""
Setup and Installation Script

Automated setup for the autonomous research agent.
"""

import os
import sys
import subprocess
from pathlib import Path


def print_banner():
    """Print setup banner."""
    print("\n" + "="*80)
    print(" "*20 + "AUTONOMOUS RESEARCH AGENT SETUP")
    print("="*80 + "\n")


def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 11):
        print("[ERROR] Python 3.11 or higher is required")
        print(f"  Current version: {sys.version}")
        return False
    print(f"[OK] Python version: {sys.version.split()[0]}")
    return True


def install_dependencies():
    """Install required dependencies."""
    print("\nInstalling dependencies...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("[OK] Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Failed to install dependencies: {e}")
        return False


def setup_environment():
    """Set up environment file."""
    env_example = Path(".env.example")
    env_file = Path(".env")
    
    if env_file.exists():
        print("\n[OK] .env file already exists")
        response = input("  Do you want to overwrite it? (y/n): ").lower()
        if response != 'y':
            return True
    
    if env_example.exists():
        # Copy .env.example to .env
        env_file.write_text(env_example.read_text())
        print("[OK] Created .env file from template")
        print("\n[WARN] IMPORTANT: Edit .env file and add your API keys!")
        return True
    else:
        print("[ERROR] .env.example not found")
        return False


def create_directories():
    """Create necessary directories."""
    print("\nCreating directories...")
    directories = [
        "data",
        "data/chromadb",
        "logs",
        "tests"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    print("[OK] Directories created")
    return True


def check_api_keys():
    """Check if API keys are configured."""
    print("\nChecking API keys...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    keys_to_check = {
        "OPENAI_API_KEY": "OpenAI",
        "ANTHROPIC_API_KEY": "Anthropic",
        "GOOGLE_API_KEY": "Google AI"
    }
    
    found_keys = []
    missing_keys = []
    
    for key, name in keys_to_check.items():
        if os.getenv(key) and os.getenv(key) != f"your_{key.lower()}_here":
            found_keys.append(name)
        else:
            missing_keys.append(name)
    
    if found_keys:
        print(f"[OK] Found API keys for: {', '.join(found_keys)}")
    
    if missing_keys:
        print(f"[WARN] Missing API keys for: {', '.join(missing_keys)}")
        print("  You need at least one AI model API key to use the agent")
    
    return len(found_keys) > 0


def run_tests():
    """Run basic tests."""
    print("\nRunning basic tests...")
    try:
        # Try importing main modules
        from src.agent import AutonomousResearchAgent
        from src.models.model_manager import ModelManager
        print("[OK] All modules imported successfully")
        return True
    except Exception as e:
        print(f"[ERROR] Import test failed: {e}")
        return False


def main():
    """Run the setup process."""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n[ERROR] Setup failed at dependency installation")
        sys.exit(1)
    
    # Create directories
    if not create_directories():
        print("\n[ERROR] Setup failed at directory creation")
        sys.exit(1)
    
    # Setup environment
    if not setup_environment():
        print("\n[ERROR] Setup failed at environment configuration")
        sys.exit(1)
    
    # Check API keys
    has_keys = check_api_keys()
    
    # Run tests
    if not run_tests():
        print("\n[WARN] Some tests failed, but you can still try to run the agent")
    
    # Final message
    print("\n" + "="*80)
    if has_keys:
        print("[OK] SETUP COMPLETE!")
        print("\nYou can now run the agent:")
        print("  python examples/basic_research.py")
        print("  python examples/interactive_agent.py")
    else:
        print("[WARN] SETUP INCOMPLETE")
        print("\nNext steps:")
        print("1. Edit the .env file and add your API keys")
        print("2. Get API keys from:")
        print("   - OpenAI: https://platform.openai.com/api-keys")
        print("   - Anthropic: https://console.anthropic.com/")
        print("   - Google AI: https://makersuite.google.com/app/apikey")
        print("3. Run: python examples/basic_research.py")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
