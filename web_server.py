"""
Web Server for Autonomous Research Agent
Launch a web interface to interact with your research agent
"""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
from dotenv import load_dotenv
from agent_core import AutonomousResearchAgent
import asyncio
from concurrent.futures import ThreadPoolExecutor

load_dotenv()

app = FastAPI(title="Autonomous Research Agent")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Autonomous Research Agent
agent = AutonomousResearchAgent()

# Create thread pool for blocking operations
executor = ThreadPoolExecutor(max_workers=4)

@app.get("/", response_class=HTMLResponse)
async def home():
    """Serve the main web interface"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Autonomous Research Agent</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            
            .container {
                max-width: 1200px;
                margin: 0 auto;
            }
            
            .header {
                text-align: center;
                color: white;
                margin-bottom: 30px;
            }
            
            .header h1 {
                font-size: 2.5rem;
                margin-bottom: 10px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            }
            
            .header p {
                font-size: 1.2rem;
                opacity: 0.9;
            }
            
            .main-card {
                background: white;
                border-radius: 20px;
                padding: 30px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }
            
            .search-section {
                margin-bottom: 30px;
            }
            
            .quick-topics {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 15px;
                margin-bottom: 20px;
            }
            
            .topic-btn {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                padding: 15px 20px;
                border-radius: 10px;
                cursor: pointer;
                font-size: 1rem;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            
            .topic-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
            }
            
            .custom-search {
                display: flex;
                gap: 10px;
                margin-top: 20px;
            }
            
            #queryInput {
                flex: 1;
                padding: 15px;
                border: 2px solid #e0e0e0;
                border-radius: 10px;
                font-size: 1rem;
                transition: border-color 0.3s;
            }
            
            #queryInput:focus {
                outline: none;
                border-color: #667eea;
            }
            
            #searchBtn {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                padding: 15px 30px;
                border-radius: 10px;
                cursor: pointer;
                font-size: 1rem;
                font-weight: bold;
                transition: transform 0.2s;
            }
            
            #searchBtn:hover:not(:disabled) {
                transform: scale(1.05);
            }
            
            #searchBtn:disabled {
                opacity: 0.6;
                cursor: not-allowed;
            }
            
            .results-section {
                margin-top: 30px;
            }
            
            .loading {
                text-align: center;
                padding: 40px;
                display: none;
            }
            
            .loading.active {
                display: block;
            }
            
            .spinner {
                border: 4px solid #f3f3f3;
                border-top: 4px solid #667eea;
                border-radius: 50%;
                width: 50px;
                height: 50px;
                animation: spin 1s linear infinite;
                margin: 0 auto 20px;
            }
            
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
            
            .results-card {
                background: #f8f9fa;
                border-radius: 15px;
                padding: 25px;
                margin-top: 20px;
                display: none;
                animation: fadeIn 0.5s;
            }
            
            .results-card.active {
                display: block;
            }
            
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }
            
            .results-header {
                color: #667eea;
                font-size: 1.5rem;
                margin-bottom: 15px;
                padding-bottom: 10px;
                border-bottom: 2px solid #667eea;
            }
            
            .results-content {
                color: #333;
                line-height: 1.8;
                white-space: pre-wrap;
            }
            
            .error {
                background: #fee;
                color: #c33;
                padding: 15px;
                border-radius: 10px;
                margin-top: 20px;
                display: none;
            }
            
            .error.active {
                display: block;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🤖 Autonomous Research Agent</h1>
                <p>Powered by Google Gemini AI</p>
            </div>
            
            <div class="main-card">
                <div class="search-section">
                    <h2 style="margin-bottom: 20px; color: #333;">Quick Research Topics</h2>
                    <div class="quick-topics">
                        <button class="topic-btn" onclick="research('Latest developments in artificial intelligence and machine learning')">
                            🤖 AI Developments
                        </button>
                        <button class="topic-btn" onclick="research('Climate change impacts and solutions')">
                            🌍 Climate Change
                        </button>
                        <button class="topic-btn" onclick="research('Recent breakthroughs in quantum computing')">
                            ⚛️ Quantum Computing
                        </button>
                        <button class="topic-btn" onclick="research('Future of space exploration and missions')">
                            🚀 Space Exploration
                        </button>
                    </div>
                    
                    <div class="custom-search">
                        <input type="text" id="queryInput" placeholder="Enter your custom research query..." 
                               onkeypress="if(event.key==='Enter') customResearch()">
                        <button id="searchBtn" onclick="customResearch()">🔍 Research</button>
                    </div>
                </div>
                
                <div class="loading" id="loading">
                    <div class="spinner"></div>
                    <p style="color: #667eea; font-size: 1.1rem;">Researching... Please wait</p>
                </div>
                
                <div class="error" id="error"></div>
                
                <div class="results-section">
                    <div class="results-card" id="results">
                        <div class="results-header" id="resultsHeader"></div>
                        <div class="results-content" id="resultsContent"></div>
                    </div>
                </div>
            </div>
        </div>
        
        <script>
            async function research(query) {
                const loading = document.getElementById('loading');
                const results = document.getElementById('results');
                const resultsHeader = document.getElementById('resultsHeader');
                const resultsContent = document.getElementById('resultsContent');
                const error = document.getElementById('error');
                const searchBtn = document.getElementById('searchBtn');
                
                // Show loading
                loading.classList.add('active');
                results.classList.remove('active');
                error.classList.remove('active');
                searchBtn.disabled = true;
                
                try {
                    const response = await fetch('/research', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({ query: query })
                    });
                    
                    const data = await response.json();
                    
                    if (response.ok) {
                        resultsHeader.textContent = '📊 Research Results: ' + query;
                        resultsContent.textContent = data.result;
                        results.classList.add('active');
                    } else {
                        error.textContent = '❌ Error: ' + data.detail;
                        error.classList.add('active');
                    }
                } catch (err) {
                    error.textContent = '❌ Error: ' + err.message;
                    error.classList.add('active');
                } finally {
                    loading.classList.remove('active');
                    searchBtn.disabled = false;
                }
            }
            
            function customResearch() {
                const query = document.getElementById('queryInput').value.trim();
                if (query) {
                    research(query);
                }
            }
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.post("/research")
async def do_research(request: Request):
    """Handle research requests with full autonomous agent pipeline"""
    try:
        data = await request.json()
        query = data.get("query", "")
        
        if not query:
            return JSONResponse(
                status_code=400,
                content={"detail": "Query is required"}
            )
        
        # Run blocking research in thread pool to avoid blocking event loop
        loop = asyncio.get_event_loop()
        results = await loop.run_in_executor(executor, agent.research, query)
        
        return JSONResponse(content=results)
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"detail": str(e)}
        )

@app.get("/architecture")
async def get_architecture():
    """Get agent architecture overview"""
    return JSONResponse(content={
        "architecture": agent.get_architecture_overview()
    })

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "model": agent.model}

if __name__ == "__main__":
    print("\n" + "="*80)
    print("🚀 STARTING AUTONOMOUS RESEARCH AGENT WEB SERVER")
    print("="*80)
    print(f"\n✨ Server will be available at: http://localhost:8080")
    print(f"🤖 Using model: {agent.model}")
    print(f"🔬 Research Pipeline: 6-Stage Autonomous System")
    print("\n📌 Press CTRL+C to stop the server\n")
    print("="*80 + "\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8080)
