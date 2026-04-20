# Installation and Setup Guide

## Prerequisites

- Python 3.11 or higher
- pip package manager
- API keys for at least one AI model provider

## Quick Start

### 1. Automated Setup (Recommended)

Run the setup script to automatically install dependencies and configure the environment:

```bash
python setup.py
```

This will:
- Check Python version
- Install all required packages
- Create necessary directories
- Set up the `.env` file
- Run basic tests

### 2. Manual Setup

If you prefer manual setup:

#### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 2: Configure Environment

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
# At least one of these is required:
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=...
```

#### Step 3: Create Directories

```bash
mkdir -p data/chromadb logs
```

## Getting API Keys

### OpenAI (GPT-4, GPT-3.5)
1. Visit https://platform.openai.com/api-keys
2. Sign up or log in
3. Create a new API key
4. Add to `.env` as `OPENAI_API_KEY`

### Anthropic (Claude 3)
1. Visit https://console.anthropic.com/
2. Sign up or log in
3. Go to API Keys section
4. Create a new key
5. Add to `.env` as `ANTHROPIC_API_KEY`

### Google AI (Gemini)
1. Visit https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Create an API key
4. Add to `.env` as `GOOGLE_API_KEY`

### Search APIs (Optional)

For enhanced search capabilities:

**Tavily Search** (Recommended)
- Visit https://tavily.com/
- Sign up for free tier
- Get API key
- Add as `TAVILY_API_KEY`

**Serper (Google Search)**
- Visit https://serper.dev/
- Sign up for free credits
- Get API key
- Add as `SERPER_API_KEY`

**Note**: DuckDuckGo search works without an API key as a fallback.

## Verify Installation

Test that everything is working:

```bash
python -c "from src.agent import AutonomousResearchAgent; print('✓ Installation successful')"
```

## Running Examples

### Basic Research
```bash
python examples/basic_research.py
```

### Interactive Mode
```bash
python examples/interactive_agent.py
```

### Advanced Features
```bash
python examples/advanced_research.py
```

### API Server
```bash
python api_server.py
```

Then visit http://localhost:8000/docs for the interactive API documentation.

## Troubleshooting

### ImportError: No module named 'X'
Run: `pip install -r requirements.txt`

### API Key Error
- Verify your API keys in `.env`
- Ensure they start with the correct prefix (sk- for OpenAI, sk-ant- for Anthropic)
- Check that you have credits/quota remaining

### ChromaDB Issues
- Delete `data/chromadb` directory
- Restart the agent
- If problems persist, use in-memory fallback (automatic)

### Memory Errors
- Reduce `max_iterations` in config
- Use "quick" search_depth instead of "deep"
- Clear memory regularly with `agent.clear_memory()`

## Docker Installation (Optional)

Coming soon - Docker containerized version.

## Next Steps

- Read the [Usage Guide](USAGE.md) to learn how to use the agent
- Check [examples/](examples/) for code samples
- Review the [API Documentation](API.md) for integration
