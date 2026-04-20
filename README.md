# Autonomous Research Agent

An advanced AI-powered research agent with autonomous capabilities for web searching, document processing, reasoning, and knowledge synthesis.

## Features

- 🤖 **Multi-Model AI Integration**: Support for OpenAI, Anthropic, Google AI, and local models
- 🔍 **Advanced Web Search**: Multiple search providers (Google, Bing, DuckDuckGo, Tavily)
- 📚 **Document Processing**: PDF, Word, HTML, and text extraction
- 🧠 **Memory & Context Management**: Long-term and short-term memory systems
- 🎯 **Autonomous Planning**: ReAct and Chain-of-Thought reasoning
- 🛠️ **Tool Framework**: Extensible tool system with function calling
- 📊 **Citation Tracking**: Automatic source citation and verification
- 💾 **Vector Database**: ChromaDB for semantic search
- 🌐 **Web Scraping**: Beautiful Soup and Selenium integration
- 📝 **Report Generation**: Markdown and structured output formatting

## Architecture

```
autonomous-research-agent/
├── src/
│   ├── agent/              # Core agent logic
│   ├── models/             # AI model integrations
│   ├── tools/              # Research tools
│   ├── memory/             # Memory systems
│   ├── reasoning/          # Planning and reasoning
│   └── utils/              # Utilities
├── config/                 # Configuration files
├── tests/                  # Unit tests
└── examples/               # Usage examples
```

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

1. Copy `.env.example` to `.env`
2. Add your API keys:
   - OpenAI API key
   - Anthropic API key
   - Google API key
   - Tavily API key (for search)

## Quick Start

```python
from src.agent import AutonomousResearchAgent

agent = AutonomousResearchAgent()
result = agent.research("What are the latest developments in quantum computing?")
print(result.report)
```

## Advanced Usage

See the `examples/` directory for more complex use cases.

## License

MIT License
