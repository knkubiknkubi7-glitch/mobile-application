# Usage Guide

## Table of Contents
- [Basic Usage](#basic-usage)
- [Configuration](#configuration)
- [Features](#features)
- [Examples](#examples)
- [API Reference](#api-reference)

## Basic Usage

### Simple Research Query

```python
from src.agent import AutonomousResearchAgent

# Initialize the agent
agent = AutonomousResearchAgent()

# Conduct research
result = agent.research("What is quantum computing?")

# Access results
print(result.report)
print(f"Sources: {len(result.citations)}")
```

### With Custom Configuration

```python
from src.agent import AutonomousResearchAgent

agent = AutonomousResearchAgent(
    model_name="gpt-4-turbo-preview",  # or "claude-3-sonnet", "gemini-pro"
    verbose=True
)

result = agent.research(
    query="Explain machine learning",
    max_iterations=15,
    search_depth="deep"  # "quick", "balanced", or "deep"
)
```

## Configuration

### Environment Variables

Configure the agent through `.env` file:

```env
# Model Settings
DEFAULT_MODEL=gpt-4-turbo-preview
DEFAULT_TEMPERATURE=0.7
MAX_TOKENS=4096

# Agent Settings
MAX_ITERATIONS=10
VERBOSE=true
ENABLE_CITATIONS=true

# Search Settings
DEFAULT_SEARCH_PROVIDER=tavily
MAX_SEARCH_RESULTS=10
```

### Programmatic Configuration

```python
from src.utils.config import Config
from src.agent import AutonomousResearchAgent

config = Config()
config.max_iterations = 20
config.enable_citations = True

agent = AutonomousResearchAgent(config=config)
```

## Features

### 1. Multi-Model Support

Switch between different AI models:

```python
agent = AutonomousResearchAgent(model_name="gpt-4-turbo-preview")

# Switch to Claude
agent.switch_model("claude-3-sonnet")

# Switch to Gemini
agent.switch_model("gemini-pro")
```

Supported models:
- OpenAI: `gpt-4`, `gpt-4-turbo`, `gpt-4-turbo-preview`, `gpt-3.5-turbo`
- Anthropic: `claude-3-opus`, `claude-3-sonnet`, `claude-3-haiku`
- Google: `gemini-pro`, `gemini-ultra`

### 2. Web Search

The agent automatically searches the web using configured providers:

```python
result = agent.research(
    "Latest developments in AI",
    search_depth="deep"  # More thorough search
)
```

Search providers (in order of preference):
1. Tavily (requires API key) - Best results
2. Serper (requires API key) - Google search
3. DuckDuckGo (no API key) - Free fallback

### 3. Web Scraping

Extract content from web pages:

```python
from src.tools.web_scraper import WebScraperTool

scraper = WebScraperTool()
result = scraper.execute(url="https://example.com/article")

print(result["title"])
print(result["text"])
```

### 4. Document Processing

Process PDF, DOCX, and TXT files:

```python
from src.tools.document_processor import DocumentProcessorTool

processor = DocumentProcessorTool()
result = processor.execute(file_path="./document.pdf")

print(result["text"])

# Analyze the document
analysis = agent.research(
    f"Summarize this document: {result['text'][:5000]}"
)
```

### 5. Memory Management

The agent maintains context across queries:

```python
# First query
result1 = agent.research("What is Python?")

# Related query - agent uses memory
result2 = agent.research("What are its main use cases?")

# Check memory stats
stats = agent.memory.get_stats()
print(f"Memory items: {stats['long_term_items']}")

# Search memory
memories = agent.memory.search_long_term("Python", n_results=5)

# Clear memory
agent.clear_memory()
```

### 6. Citations and Sources

Access sources used in research:

```python
result = agent.research("Climate change effects", include_citations=True)

for citation in result.citations:
    print(f"Title: {citation.title}")
    print(f"URL: {citation.url}")
    print(f"Snippet: {citation.snippet}")
    print(f"Relevance: {citation.relevance_score}")
    print("---")
```

### 7. Reasoning Trace

Examine the agent's reasoning process:

```python
result = agent.research("Complex topic")

for step in result.reasoning_trace:
    print(f"Iteration: {step['iteration']}")
    print(f"Thought: {step.get('thought', '')}")
    print(f"Action: {step.get('action', '')}")
    print(f"Observation: {step.get('observation', '')}")
    print("---")
```

## Examples

### Example 1: Comparative Analysis

```python
agent = AutonomousResearchAgent()

result = agent.research(
    "Compare React vs Vue.js for web development in 2024",
    search_depth="balanced"
)

print(result.report)
```

### Example 2: Multi-Step Research

```python
# Research multiple related topics
topics = [
    "What is blockchain?",
    "How does Bitcoin use blockchain?",
    "What are smart contracts?"
]

for topic in topics:
    result = agent.research(topic)
    print(f"\n=== {topic} ===")
    print(result.report[:500] + "...\n")
```

### Example 3: Document Analysis

```python
from src.tools.document_processor import DocumentProcessorTool

# Process document
processor = DocumentProcessorTool()
doc_result = processor.execute(file_path="research_paper.pdf")

# Analyze with agent
if doc_result["success"]:
    analysis = agent.research(
        f"Analyze this research paper and provide key insights:\n\n{doc_result['text'][:4000]}"
    )
    print(analysis.report)
```

### Example 4: Interactive Session

```python
agent = AutonomousResearchAgent(verbose=False)

while True:
    query = input("\nEnter your research query (or 'quit'): ")
    if query.lower() == 'quit':
        break
    
    result = agent.research(query)
    print(f"\n{result.report}\n")
    print(f"Sources: {len(result.citations)}")
```

### Example 5: API Integration

```python
from fastapi import FastAPI
from src.agent import AutonomousResearchAgent

app = FastAPI()
agent = AutonomousResearchAgent()

@app.post("/research")
async def research_endpoint(query: str):
    result = agent.research(query)
    return {
        "report": result.report,
        "citations": [
            {"url": c.url, "title": c.title}
            for c in result.citations
        ]
    }
```

## API Reference

### AutonomousResearchAgent

**Constructor**
```python
AutonomousResearchAgent(
    model_name: Optional[str] = None,
    config: Optional[Config] = None,
    verbose: bool = True
)
```

**Methods**

- `research(query, max_iterations, include_citations, search_depth)` - Conduct research
- `switch_model(model_name)` - Switch AI model
- `clear_memory()` - Clear agent memory
- `get_available_tools()` - List available tools

### ResearchResult

**Attributes**
- `query` - Original query
- `report` - Generated report
- `citations` - List of citations
- `reasoning_trace` - Agent's reasoning steps
- `tools_used` - Tools used during research
- `total_iterations` - Number of iterations
- `success` - Whether research succeeded
- `metadata` - Additional metadata

**Methods**
- `to_dict()` - Convert to dictionary
- `get_summary()` - Get brief summary

## Best Practices

1. **Start with balanced search depth** - Adjust based on needs
2. **Enable citations** - Track sources for credibility
3. **Use appropriate iteration limits** - More iterations = more thorough but slower
4. **Clear memory periodically** - Prevent context overflow
5. **Handle errors gracefully** - Check `result.success` before accessing report
6. **Monitor token usage** - Be aware of API costs
7. **Use verbose mode during development** - Disable in production

## Troubleshooting

**Agent returns incomplete results**
- Increase `max_iterations`
- Use "deep" search depth
- Check API keys are valid

**Search not finding relevant results**
- Try different search provider (Tavily recommended)
- Rephrase query
- Enable more search results in config

**Memory errors**
- Clear memory with `agent.clear_memory()`
- Reduce iteration count
- Check ChromaDB storage

**Slow performance**
- Use "quick" search depth
- Reduce max_iterations
- Switch to faster model (gpt-3.5-turbo, claude-3-haiku)

## Additional Resources

- [API Server Documentation](API.md)
- [Examples Directory](examples/)
- [GitHub Issues](https://github.com/yourusername/autonomous-research-agent/issues)
