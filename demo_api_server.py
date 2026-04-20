"""Demo API Server - Returns sample research data for frontend testing"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Autonomous Research Agent Demo")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ResearchRequest(BaseModel):
    query: str
    search_depth: Optional[str] = "balanced"
    include_citations: bool = True

# Sample research data
SAMPLE_REPORTS = {
    "artificial intelligence": {
        "overview": """Artificial Intelligence (AI) refers to computer systems designed to perform tasks that typically require human intelligence. These tasks include visual perception, speech recognition, decision-making, language translation, and pattern recognition. AI has evolved from theoretical computer science in the 1950s to become one of the most transformative technologies of our time, revolutionizing industries from healthcare to finance.""",
        "how_it_works": """## Core Components:
- **Machine Learning**: Systems that learn from data without explicit programming
- **Neural Networks**: Brain-inspired computing structures with interconnected nodes
- **Deep Learning**: Multi-layered neural networks processing complex patterns
- **Natural Language Processing**: Understanding and generating human language
- **Computer Vision**: Interpreting and analyzing visual information

## Workflow:
1. Data Collection: Gather training data
2. Feature Extraction: Identify relevant patterns
3. Model Training: Learn patterns from data
4. Validation: Test accuracy on new data
5. Deployment: Use in real-world applications
6. Continuous Learning: Improve from new data""",
        "applications": """- **HEALTHCARE**: Diagnostic imaging analysis, drug discovery, personalized treatment plans
- **FINANCE**: Fraud detection, algorithmic trading, credit scoring
- **EDUCATION**: Personalized learning paths, automated grading, tutoring systems
- **TRANSPORTATION**: Autonomous vehicles, traffic optimization, route planning
- **RETAIL**: Recommendation systems, inventory management, customer service chatbots
- **MANUFACTURING**: Predictive maintenance, quality control, robotics""",
        "challenges": """- **Data Bias**: Training data can perpetuate societal biases
- **Explainability**: "Black box" models difficult to interpret
- **Job Displacement**: Automation replacing human workers in some sectors
- **Security**: Vulnerability to adversarial attacks and misuse
- **Ethical Concerns**: Privacy, surveillance, autonomous weapons
- **Resource Intensity**: Massive computational power and energy requirements""",
        "key_takeaway": """AI is not replacing human intelligence but augmenting it. The most successful AI implementations combine machine learning with human judgment, creativity, and ethical oversight. Organizations that understand both AI's capabilities and limitations will lead in the digital economy.""",
        "follow_up_questions": [
            "How does machine learning differ from traditional programming?",
            "What are the ethical implications of AI decision-making in criminal justice?",
            "Can artificial general intelligence (AGI) be achieved, and what would it mean?",
            "How should organizations prepare their workforce for AI integration?",
            "What regulations should govern AI development and deployment?",
            "How can we reduce bias in AI systems?",
            "What is the environmental impact of training large AI models?",
            "How do large language models learn and generate text?"
        ]
    },
    "quantum computing": {
        "overview": """Quantum computing represents a fundamental shift in computation by harnessing quantum mechanical phenomena like superposition and entanglement. Unlike classical computers that process bits as 0 or 1, quantum computers use quantum bits (qubits) that can exist in multiple states simultaneously, enabling exponentially faster processing for certain problem types.""",
        "how_it_works": """## Core Components:
- **Qubits**: Quantum bits that exist in superposition (0, 1, or both simultaneously)
- **Entanglement**: Qubits can be correlated in ways that classical bits cannot
- **Interference**: Probability amplitudes can cancel or reinforce
- **Quantum Gates**: Operations that manipulate qubit states
- **Quantum Circuits**: Sequences of gates performing computations

## Workflow:
1. Problem Encoding: Map classical problem to quantum representation
2. Qubit Initialization: Set qubits to specific quantum states
3. Quantum Operations: Apply gates to manipulate states
4. Measurement: Collapse quantum state to classical result
5. Result Interpretation: Translate quantum output to classical answer""",
        "applications": """- **DRUG DISCOVERY**: Simulating molecular interactions for pharmaceutical development
- **CRYPTOGRAPHY**: Breaking current encryption and creating quantum-secure systems
- **OPTIMIZATION**: Solving complex optimization problems in logistics and finance
- **MATERIALS SCIENCE**: Discovering new materials with desired properties
- **FINANCE**: Pricing derivatives, portfolio optimization, risk analysis
- **ARTIFICIAL INTELLIGENCE**: Accelerating machine learning algorithms""",
        "challenges": """- **Decoherence**: Quantum states are fragile and collapse with environmental interference
- **Error Rates**: Current quantum computers have high error rates needing correction
- **Scalability**: Increasing qubit counts while maintaining coherence is extremely difficult
- **Temperature**: Most quantum computers require near absolute-zero temperatures
- **Cost**: Building and maintaining quantum computers is prohibitively expensive
- **Limited Algorithms**: Only certain problem types benefit from quantum speed""",
        "key_takeaway": """Quantum computers won't replace classical computers but will solve specific problems that are intractable classically. The next 5-10 years will be critical for achieving "quantum advantage" in practical applications. Organizations should start preparing now for a quantum-enabled future.""",
        "follow_up_questions": [
            "What is quantum supremacy and has it been achieved?",
            "How close are we to building practical quantum computers?",
            "What is quantum error correction and why is it important?",
            "Which industries will benefit most from quantum computing?",
            "How will quantum computing affect cybersecurity?",
            "What are the differences between various quantum computing architectures?",
            "Can classical computers simulate quantum computers?",
            "What programming languages are used for quantum computing?"
        ]
    },
    "climate change": {
        "overview": """Climate change refers to long-term shifts in global temperatures and weather patterns, primarily driven by human activities since the Industrial Revolution. The burning of fossil fuels releases greenhouse gases that trap heat in the atmosphere, causing unprecedented warming that is already impacting ecosystems, economies, and human societies worldwide.""",
        "how_it_works": """## Core Components:
- **Greenhouse Effect**: Gases trap heat radiation in atmosphere
- **Carbon Cycle**: Movement of carbon through atmosphere, biosphere, and geosphere
- **Albedo Effect**: Surface reflectivity affecting heat absorption
- **Ocean Currents**: Heat distribution and absorption mechanisms
- **Feedback Loops**: Amplifying or dampening climate effects

## Workflow:
1. Emissions: Fossil fuel combustion releases CO2 and other gases
2. Accumulation: Gases build up in atmosphere over decades
3. Warming: Increased greenhouse gases trap more heat
4. Feedback: Melting ice, ocean warming trigger additional warming
5. Impacts: Temperature changes affect weather, ecosystems, human systems""",
        "applications": """- **RENEWABLE ENERGY**: Solar, wind, hydro technologies reducing emissions
- **CARBON CAPTURE**: Technologies removing CO2 from atmosphere
- **SUSTAINABLE AGRICULTURE**: Climate-smart farming practices
- **GREEN BUILDING**: Energy-efficient construction and renovation
- **CLIMATE ADAPTATION**: Infrastructure resilient to climate impacts
- **POLICY DEVELOPMENT**: Evidence-based climate regulations and incentives""",
        "challenges": """- **Political Resistance**: Fossil fuel industries lobbying against climate action
- **Economic Costs**: Transition to clean energy requires massive investment
- **Equity Issues**: Developing nations bear disproportionate climate impacts
- **Technology Gaps**: Some emissions (aviation, cement) lack viable alternatives
- **Public Awareness**: Misinformation and denial slow action
- **Inertia**: Climate systems respond slowly; impacts lag emissions by decades""",
        "key_takeaway": """We have a rapidly closing window to prevent catastrophic climate change. The solution requires rapid decarbonization of energy systems, protection and restoration of natural carbon sinks, and adaptation strategies for inevitable impacts already in motion. Action is not only environmentally necessary but economically beneficial.""",
        "follow_up_questions": [
            "What are the most impactful individual actions to reduce carbon footprint?",
            "How effective is carbon offsetting in addressing climate change?",
            "What role do forests play in climate regulation?",
            "Can geoengineering save us from climate disaster?",
            "How are climate impacts distributed globally and unequally?",
            "What are tipping points in climate systems?",
            "How does climate change affect food security?",
            "What international agreements are driving climate action?"
        ]
    }
}

def generate_generic_report(topic: str) -> dict:
    """Generate a simple, easy-to-understand report for any topic"""
    
    # Check if it's a business plan request
    is_business_plan = 'business' in topic.lower() or 'roadmap' in topic.lower() or 'startup' in topic.lower() or 'strategy' in topic.lower()
    
    if is_business_plan:
        report = f"""================================================================================
{topic.upper()} - BUSINESS ROADMAP
================================================================================

🔑 HOW IT WORKS
--------------------------------------------------------------------------------

Think of a business roadmap like a map for a journey. It shows:
- WHERE YOU ARE NOW: Your current position and capabilities
- WHERE YOU WANT TO GO: Your goals and vision
- HOW YOU'LL GET THERE: The steps and timeline
- WHO HELPS YOU: Your team, partners, and resources

SIMPLE TIMELINE:

📍 PHASE 1: UNDERSTAND & PLAN (Month 1-2)
What to do: Look at where you are, what you're good at, what customers want
Why: Build strong foundation for everything else

📍 PHASE 2: QUICK WINS (Month 3-6)
What to do: Make quick improvements, make money, get customers excited
Why: Build momentum and show progress

📍 PHASE 3: GROW & BUILD (Month 7-18)
What to do: Get bigger, hire people, improve systems, enter new markets
Why: Sustainable growth that lasts

📍 PHASE 4: EXPAND & SCALE (Year 2+)
What to do: Grow nationwide or globally, become industry leader
Why: Long-term success and maximum impact

⚙️ REAL-WORLD APPLICATIONS
--------------------------------------------------------------------------------

DIFFERENT BUSINESS TYPES:

Tech Startup:
- Month 1: Build MVP (Minimum Viable Product)
- Month 2-3: Get first customers, listen to feedback
- Month 4-6: Add features customers want
- Month 7+: Scale with bigger team

E-Commerce Business:
- Month 1: Set up store, build inventory
- Month 2-3: Get first sales, improve products
- Month 4-6: Expand product line, improve marketing
- Month 7+: Open new markets, build brand

Service Business:
- Month 1: Define services, set up business
- Month 2-3: Get first clients, deliver great service
- Month 4-6: Build reputation, get referrals
- Month 7+: Hire team, scale services

🚨 CHALLENGES & RISKS
--------------------------------------------------------------------------------

COMMON PROBLEMS:

Money Problems:
- Running out of money before getting customers
- Spending on wrong things
- Not tracking finances carefully
- Solution: Plan budget carefully, track spending daily

Team Problems:
- Hard to find right people
- Team members leave
- Communication breaks down
- Solution: Hire carefully, pay fairly, communicate clearly

Market Problems:
- Customers don't want what you're selling
- Competition is stronger than expected
- Market is smaller than expected
- Solution: Talk to customers early, be flexible to change

✅ KEY TAKEAWAY
--------------------------------------------------------------------------------

A business roadmap is like a GPS for your business. Even if you change direction (which usually happens), having a plan helps you:
✓ Stay focused on what matters
✓ Know if you're going in the right direction
✓ Make faster decisions
✓ Explain your plan to investors, employees, partners
✓ Celebrate progress

REMEMBER: Your first plan won't be perfect. Be ready to change it based on what you learn!

## SUGGESTED FOLLOW-UP RESEARCH QUESTIONS

1. What business model should I choose?
2. How much money do I need to start?
3. How do I find my first customers?
4. What should I do if things don't go as planned?
5. How do I know if my business is actually working?
6. When should I hire people?
7. How do I compete with bigger companies?
8. What legal things do I need to handle?
9. How do I grow without running out of money?
10. When should I ask for investment?
"""
    else:
        # Simple, beginner-friendly format
        report = f"""================================================================================
{topic.upper()} - EASY EXPLANATION
================================================================================

SIMPLE INTRO:
{topic.capitalize()} might sound complicated, but here's the simple version. It's something that affects many people and industries, and it's becoming more important every day.

🔑 HOW IT WORKS
--------------------------------------------------------------------------------

BASIC BUILDING BLOCKS:
Think of {topic} like building blocks:
- FOUNDATION: The core ideas you need to understand
- STRUCTURE: How the parts fit together
- PURPOSE: What it's used for and why it matters
- FUTURE: Where it's going and what's next

SIMPLE PROCESS:
1️⃣ STEP ONE: Start with basics - understand the fundamentals
2️⃣ STEP TWO: See how it works - look at real examples
3️⃣ STEP THREE: Understand impact - what changes because of this
4️⃣ STEP FOUR: Think future - where is this heading

⚙️ REAL-WORLD APPLICATIONS
--------------------------------------------------------------------------------

WHERE YOU SEE IT IN DAILY LIFE:

IN BUSINESS:
- Companies use this to make more money
- Workers need skills in this area
- It creates new job opportunities

IN HOME LIFE:
- You use technology related to this at home
- It affects products you buy
- It impacts services you use

IN SOCIETY:
- Governments make decisions about this
- It affects the environment or people
- It creates both good and bad changes

IN FUTURE:
- Rapid growth expected in next 5 years
- New jobs will be created
- New challenges will appear

🚨 PROBLEMS & CHALLENGES
--------------------------------------------------------------------------------

PROBLEMS TODAY:

Money Problems:
- Still expensive or not accessible to everyone
- Limited investment or resources
- Cost vs. benefit concerns

People Problems:
- Not enough experts or skilled people
- Training and education lag behind
- Lack of awareness or understanding

Practical Problems:
- Technology not ready yet
- Rules and laws don't fit the situation
- Resistance to change from old systems

🌍 Impact:
- Affects jobs: Some jobs disappear, others are created
- Affects environment: Can be positive or negative
- Affects people: Not everyone benefits equally

✅ WHY THIS MATTERS
--------------------------------------------------------------------------------

The simple truth about {topic}:

✓ It's changing quickly and affecting everyone
✓ Understanding it helps you make better decisions
✓ It creates both opportunities and challenges
✓ The future depends on how we handle it today
✓ It's worth learning about now

WHAT YOU SHOULD DO:
- Learn more about what interests you most
- Think about how it affects your life
- Stay updated as things change
- Don't be afraid to ask questions

## SUGGESTED FOLLOW-UP RESEARCH QUESTIONS

1. What's the simplest way to explain this to someone new?
2. How does this affect my job or career?
3. What will change in the next 5 years?
4. What should I learn more about?
5. Who are the key people doing important work here?
6. What are the biggest misconceptions people have?
7. How can I get involved or learn more?
8. What companies are leading in this area?
9. How much money is being invested in this?
10. What exciting breakthroughs are happening?
"""
    return report

@app.post("/research")
async def research(request: ResearchRequest):
    """Conduct research on a topic"""
    query_lower = request.query.lower()
    
    # Try to match with sample data first
    for key in SAMPLE_REPORTS:
        if key in query_lower:
            report_data = SAMPLE_REPORTS[key]
            
            # Build formatted report
            report = f"""================================================================================
{query_lower.upper()}
================================================================================

{report_data['overview']}

🔑 HOW IT WORKS
--------------------------------------------------------------------------------

{report_data['how_it_works']}

⚙️ REAL-WORLD APPLICATIONS
--------------------------------------------------------------------------------

{report_data['applications']}

🚨 CHALLENGES & RISKS
--------------------------------------------------------------------------------

{report_data['challenges']}

✅ KEY TAKEAWAY
--------------------------------------------------------------------------------

{report_data['key_takeaway']}

## SUGGESTED FOLLOW-UP RESEARCH QUESTIONS

"""
            for i, q in enumerate(report_data['follow_up_questions'], 1):
                report += f"{i}. {q}\n"
            
            return {
                "success": True,
                "query": request.query,
                "report": report,
                "final_output": report,
                "stages": [
                    {"name": "Information Gathering", "status": "complete", "progress": 100},
                    {"name": "Analysis", "status": "complete", "progress": 100},
                    {"name": "Synthesis", "status": "complete", "progress": 100},
                    {"name": "Report Generation", "status": "complete", "progress": 100},
                    {"name": "Citation Assembly", "status": "complete", "progress": 100},
                ],
                "citations": [
                    {
                        "url": "https://example.com/research",
                        "title": "Research Sources",
                        "snippet": "Sample citation for demonstration",
                        "relevance_score": 0.95
                    }
                ],
                "metadata": {
                    "search_depth": request.search_depth,
                    "model_used": "demo-mode"
                }
            }
    
    # Generate generic report for any other query
    report = generate_generic_report(request.query)
    
    return {
        "success": True,
        "query": request.query,
        "report": report,
        "final_output": report,
        "stages": [
            {"name": "Information Gathering", "status": "complete", "progress": 100},
            {"name": "Analysis", "status": "complete", "progress": 100},
            {"name": "Synthesis", "status": "complete", "progress": 100},
            {"name": "Report Generation", "status": "complete", "progress": 100},
            {"name": "Citation Assembly", "status": "complete", "progress": 100},
        ],
        "citations": [
            {
                "url": "https://example.com/research",
                "title": "Research Sources",
                "snippet": f"Research information about {request.query}",
                "relevance_score": 0.90
            }
        ],
        "metadata": {
            "search_depth": request.search_depth,
            "model_used": "demo-mode"
        }
    }

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "status": "running",
        "message": "Autonomous Research Agent - Demo Mode",
        "docs": "http://localhost:8000/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
