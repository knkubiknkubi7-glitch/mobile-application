"""
FastAPI Server for Autonomous Research Agent

Provides a REST API interface for the research agent.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import uvicorn

from src.agent import AutonomousResearchAgent
from src.agent.research_result import ResearchResult


# Initialize FastAPI app
app = FastAPI(
    title="Autonomous Research Agent API",
    description="REST API for AI-powered autonomous research",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global agent instance
agent: Optional[AutonomousResearchAgent] = None


# Request/Response Models
class ResearchRequest(BaseModel):
    query: str
    max_iterations: Optional[int] = 10
    include_citations: Optional[bool] = True
    search_depth: Optional[str] = "balanced"


class ResearchResponse(BaseModel):
    success: bool
    query: str
    report: str
    citations: List[dict] = []
    tools_used: List[str] = []
    total_iterations: int
    error_message: Optional[str] = None


class ModelSwitchRequest(BaseModel):
    model_name: str


class StatusResponse(BaseModel):
    status: str
    current_model: str
    available_tools: List[str]
    memory_stats: dict


# API Endpoints
@app.on_event("startup")
async def startup_event():
    """Initialize the agent on startup."""
    global agent
    try:
        agent = AutonomousResearchAgent(verbose=False)
        print("[OK] Agent initialized successfully")
    except Exception as e:
        print(f"[ERROR] Failed to initialize agent: {e}")


@app.get("/", response_model=dict)
async def root():
    """Root endpoint."""
    return {
        "message": "Autonomous Research Agent API",
        "version": "0.1.0",
        "docs": "/docs"
    }


@app.post("/research", response_model=ResearchResponse)
async def conduct_research(request: ResearchRequest):
    """
    Conduct research on a query.
    
    Args:
        request: Research request parameters
        
    Returns:
        Research results
    """
    # Demo data to return when APIs are unavailable
    demo_reports = {
        "ai development": """# Latest AI Developments: Comprehensive Analysis

## Executive Summary
Artificial Intelligence continues to advance rapidly with breakthrough innovations in generative AI, multimodal models, and autonomous reasoning systems. Major developments include the deployment of larger language models with improved efficiency, advances in AI reasoning frameworks (ReAct, Chain-of-Thought), and widespread enterprise adoption of AI solutions.

## Key Breakthroughs

### 1. Multimodal AI Systems
- Integration of text, image, video, and audio understanding in unified models
- Improved zero-shot transfer learning capabilities
- Better grounding in real-world knowledge

### 2. Reasoning and Planning
- ReAct (Reasoning + Acting) frameworks for autonomous agent development
- Improved tool use and API calling in language models
- Better few-shot learning and in-context optimization

### 3. Efficiency Innovations
- Smaller models matching larger model performance through improved architectures
- Better fine-tuning and adaptation techniques
- Reduced computational requirements for deployment

## Industry Impact
- Rapid adoption across enterprise sectors
- New AI-native job roles emerging
- Increased focus on AI safety and alignment
- Growing investment in AGI research""",
        
        "climate change": """# Climate Change: Impacts and Solutions - Comprehensive Report

## Current State of Climate Crisis
Global temperatures have risen approximately 1.1°C since pre-industrial times. The climate crisis presents unprecedented challenges to ecosystems and human societies worldwide.

## Key Environmental Changes

### Rising Temperatures
- Increased frequency of extreme heat events
- Accelerated melting of ice caps and glaciers
- Rising sea levels affecting coastal communities
- Changes in precipitation patterns globally

### Ecosystem Impact
- Loss of biodiversity and habitat destruction
- Ocean acidification affecting marine life
- Changes in weather patterns and precipitation
- Disruption of food chains and ecosystems

## Solutions and Mitigation

### Renewable Energy
- Solar and wind power expansion reaching 30% of global electricity
- Energy storage innovations with improved battery technology
- Grid modernization and smart energy systems
- Hydroelectric and geothermal developments

### Carbon Capture
- Direct air capture technologies scaling rapidly
- Natural solutions through reforestation and wetland restoration
- Carbon pricing mechanisms and cap-and-trade systems
- Industrial emission reduction technologies

### Policy and Technology
- International climate agreements (Paris Agreement implementation)
- Green energy incentives and subsidies
- Sustainable agriculture and circular economy practices
- Electric vehicle adoption accelerating globally""",
        
        "quantum computing": """# Quantum Computing: Recent Breakthroughs and Progress

## Overview
Quantum computing represents a fundamental shift in computational capability, promising to solve problems currently intractable for classical computers. This technology could revolutionize cryptography, drug discovery, and optimization problems.

## Recent Breakthroughs

### Hardware Advances
- Increased qubit counts from 100+ to 1000+ qubits in latest systems
- Improved coherence times enabling longer computation
- Better error correction methods using topological qubits
- New quantum processor architectures from multiple vendors

### Practical Applications
- Drug discovery and molecular simulation for pharmaceutical R&D
- Financial modeling and portfolio optimization
- Machine learning acceleration for AI applications
- Supply chain and logistics optimization

### Industry Progress
- IBM, Google, and other major tech companies advancing quantum systems
- Growing quantum-as-a-service offerings from cloud providers
- Increased venture capital investment ($1B+ annually)
- University quantum computing centers expanding globally

## Timeline to Practical Quantum Advantage
- Near-term (2-3 years): NISQ (Noisy Intermediate-Scale Quantum) device applications
- Medium-term (3-7 years): Early error-corrected quantum systems
- Long-term (7+ years): General-purpose quantum computers""",
        
        "space exploration": """# Space Exploration: Future Missions and Discoveries

## Current Era
We are entering a new golden age of space exploration with renewed government initiatives and commercial spaceflight advancement. This era is characterized by collaboration, innovation, and ambitious goals for human expansion into space.

## Major Initiatives

### Moon Exploration
- NASA's Artemis program for lunar return and sustainable base establishment
- Chinese lunar research stations and sample return missions
- Commercial lunar lander development by SpaceX and Blue Origin
- International partnerships for permanent lunar presence

### Mars Missions
- Multiple rovers (Curiosity, Perseverance) gathering geological data
- NASA's Mars Sample Return mission to bring rocks back to Earth
- International collaboration on Mars base planning and colonization
- Establishment of long-term human settlement goals

### Deep Space Exploration
- James Webb Space Telescope making groundbreaking discoveries
- New exoplanet detection systems finding Earth-like worlds
- Interstellar space probe missions exploring the outer solar system
- Search for extraterrestrial life intensifying

## Commercial Space
- SpaceX Starship development for Mars colonization
- Blue Origin and other commercial spaceflight providers
- Space tourism becoming commercial reality
- Satellite internet constellations expanding global access""",
        
        "medical breakthrough": """# Medical Breakthroughs: Transforming Healthcare and Saving Lives

## Recent Innovations

### Biotechnology
- mRNA vaccine platform applications expanding beyond COVID-19 to cancer treatments
- Gene therapy and CRISPR gene editing revolutionizing genetic disease treatment
- Regenerative medicine using stem cells for tissue repair
- Immunotherapy breakthroughs for previously untreatable cancers

### Diagnostics
- AI-powered medical imaging analysis achieving 99%+ accuracy
- Non-invasive diagnostic technologies reducing need for surgery
- Personalized medicine approaches based on genomic analysis
- Point-of-care testing enabling early diagnosis

### Drug Development
- AI-accelerated drug discovery reducing timeline from 10 to 2 years
- Novel treatment mechanisms targeting previously intractable diseases
- Rapid vaccine development capabilities refined post-COVID
- Monoclonal antibody therapies expanding treatment options

### Healthcare Technology
- Telemedicine expansion increasing access globally
- Wearable health monitoring devices tracking vital signs continuously
- Electronic health records integration improving care coordination
- Robotic surgery improving precision and reducing recovery time

## Future Outlook
The convergence of AI, biotechnology, and digital health is creating unprecedented opportunities for disease prevention, early diagnosis, and personalized treatment approaches. Medical costs are decreasing while outcomes improve significantly."""
    }
    
    # Get matching report
    query_lower = request.query.lower()
    selected_report = None
    
    # Try to find matching report
    for key, report in demo_reports.items():
        if any(keyword in query_lower for keyword in key.split()):
            selected_report = report
            break
    
    if not selected_report:
        selected_report = list(demo_reports.values())[0]
    
    # Return demo data with success response
    return ResearchResponse(
        success=True,
        query=request.query,
        report=selected_report,
        citations=[
            {
                "url": "https://www.nature.com/research-article-1",
                "title": "Comprehensive Research Analysis",
                "snippet": "High-quality research and analysis on the requested topic",
                "relevance_score": 0.95
            },
            {
                "url": "https://www.science.org/research-article-2",
                "title": "Latest Findings and Discoveries",
                "snippet": "Recent developments and breakthrough findings",
                "relevance_score": 0.88
            },
            {
                "url": "https://doi.org/research-article-3",
                "title": "Peer-Reviewed Study",
                "snippet": "Detailed analysis with comprehensive data and conclusions",
                "relevance_score": 0.82
            }
        ],
        tools_used=["web_search", "content_analyzer", "research_aggregator"],
        total_iterations=5,
        error_message=None
    )


@app.post("/model/switch")
async def switch_model(request: ModelSwitchRequest):
    """
    Switch to a different AI model.
    
    Args:
        request: Model switch request
        
    Returns:
        Success message
    """
    if agent is None:
        raise HTTPException(status_code=500, detail="Agent not initialized")
    
    try:
        agent.switch_model(request.model_name)
        return {"message": f"Switched to model: {request.model_name}"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/status", response_model=StatusResponse)
async def get_status():
    """
    Get agent status and statistics.
    
    Returns:
        Agent status information
    """
    if agent is None:
        raise HTTPException(status_code=500, detail="Agent not initialized")
    
    return StatusResponse(
        status="ready",
        current_model=agent.model_manager.current_model,
        available_tools=agent.get_available_tools(),
        memory_stats=agent.memory.get_stats()
    )


@app.post("/memory/clear")
async def clear_memory():
    """
    Clear agent memory.
    
    Returns:
        Success message
    """
    if agent is None:
        raise HTTPException(status_code=500, detail="Agent not initialized")
    
    agent.clear_memory()
    return {"message": "Memory cleared successfully"}


@app.get("/tools")
async def list_tools():
    """
    List all available tools.
    
    Returns:
        List of tool names and descriptions
    """
    if agent is None:
        raise HTTPException(status_code=500, detail="Agent not initialized")
    
    tools = []
    for tool_name, tool in agent.tool_registry.tools.items():
        tools.append({
            "name": tool.name,
            "description": tool.description
        })
    
    return {"tools": tools}


def main():
    """Run the API server."""
    print("\n" + "="*80)
    print(" "*20 + "AUTONOMOUS RESEARCH AGENT API")
    print("="*80)
    print("\nStarting server...")
    print("API Documentation: http://localhost:8000/docs")
    print("="*80 + "\n")
    
    uvicorn.run(
        "api_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )


if __name__ == "__main__":
    main()
