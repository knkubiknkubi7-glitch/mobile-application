"""
Autonomous Research Agent - Complete Architecture
Implements: Goal Understanding → Planning → Information Gathering → 
            Memory & Concept Testing → Reasoning & Analysis → 
            Self Evaluation → Output Generation
"""

from typing import Dict, List, Any
from google import genai
import os
from dotenv import load_dotenv
from spell_checker import SpellChecker

load_dotenv()

class AutonomousResearchAgent:
    """
    Multi-stage autonomous research agent that follows human-like research process
    """
    
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        self.client = genai.Client(api_key=self.api_key)
        self.model = "gemini-2.5-flash"
        self.research_memory = []
        self.concepts = []
        self.spell_checker = SpellChecker()
        
    def research(self, user_query: str) -> Dict[str, Any]:
        """
        Execute complete autonomous research pipeline
        
        Stages:
        1. Goal Understanding & Planning
        2. Information Gathering
        3. Memory & Concept Testing
        4. Reasoning & Analysis
        5. Self Evaluation
        6. Output Generation
        """
        
        results = {
            "query": user_query,
            "stages": [],
            "final_output": ""
        }
        
        # Stage 1: Goal Understanding & Planning
        stage1 = self._stage1_goal_and_planning(user_query)
        results["stages"].append(stage1)
        
        # Stage 2: Information Gathering
        stage2 = self._stage2_information_gathering(user_query, stage1["plan"])
        results["stages"].append(stage2)
        
        # Stage 3: Memory & Concept Testing
        stage3 = self._stage3_memory_and_concepts(stage2["information"])
        results["stages"].append(stage3)
        
        # Stage 4: Reasoning & Analysis
        stage4 = self._stage4_reasoning_and_analysis(stage3["concepts"])
        results["stages"].append(stage4)
        
        # Stage 5: Self Evaluation
        stage5 = self._stage5_self_evaluation(stage4["analysis"], user_query)
        results["stages"].append(stage5)
        
        # Stage 6: Output Generation
        stage6 = self._stage6_output_generation(
            user_query, 
            stage4["analysis"], 
            stage5["evaluation"]
        )
        results["stages"].append(stage6)
        results["final_output"] = stage6["output"]
        
        return results
    
    def _stage1_goal_and_planning(self, query: str) -> Dict[str, Any]:
        """
        Stage 1: Understanding the goal and creating a research plan
        """
        prompt = f"""You are an autonomous research agent in the PLANNING stage.

User Query: {query}

Your tasks:
1. Understand the core goal of this research
2. Break down the query into key research questions
3. Create a step-by-step research plan

Provide your response in this format:
GOAL: [One sentence describing the main objective]

KEY QUESTIONS:
- Question 1
- Question 2
- Question 3

RESEARCH PLAN:
1. [Step 1]
2. [Step 2]
3. [Step 3]
"""
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={'temperature': 0.7, 'max_output_tokens': 800}
        )
        
        # Fix spelling in response
        corrected_text = self.spell_checker.clean_text(response.text)
        
        return {
            "stage": "1. Goal Understanding & Planning",
            "status": "✅ Complete",
            "plan": corrected_text
        }
    
    def _stage2_information_gathering(self, query: str, plan: str) -> Dict[str, Any]:
        """
        Stage 2: Gathering information based on the plan
        """
        prompt = f"""You are an autonomous research agent in the INFORMATION GATHERING stage.

Original Query: {query}

Research Plan:
{plan}

Your task: Gather comprehensive information to answer the research questions. 
Include:
- Key facts and data
- Recent developments
- Important statistics
- Expert perspectives
- Real-world examples

Provide detailed, factual information organized by topic.
"""
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={'temperature': 0.6, 'max_output_tokens': 1500}
        )
        
        # Fix spelling in response
        corrected_text = self.spell_checker.clean_text(response.text)
        self.research_memory.append(corrected_text)
        
        return {
            "stage": "2. Information Gathering",
            "status": "✅ Complete",
            "information": corrected_text
        }
    
    def _stage3_memory_and_concepts(self, information: str) -> Dict[str, Any]:
        """
        Stage 3: Extracting key concepts and storing in memory
        """
        prompt = f"""You are an autonomous research agent in the CONCEPT EXTRACTION stage.

Gathered Information:
{information[:1500]}...

Your tasks:
1. Extract key concepts and themes
2. Identify patterns and connections
3. Note important relationships between ideas

Provide:
KEY CONCEPTS:
- Concept 1: [Brief explanation]
- Concept 2: [Brief explanation]
- Concept 3: [Brief explanation]

PATTERNS & CONNECTIONS:
- Connection 1
- Connection 2
"""
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={'temperature': 0.5, 'max_output_tokens': 800}
        )
        
        # Fix spelling in response
        corrected_text = self.spell_checker.clean_text(response.text)
        self.concepts.append(corrected_text)
        
        return {
            "stage": "3. Memory & Concept Testing",
            "status": "✅ Complete",
            "concepts": corrected_text
        }
    
    def _stage4_reasoning_and_analysis(self, concepts: str) -> Dict[str, Any]:
        """
        Stage 4: Deep reasoning and analysis
        """
        prompt = f"""You are an autonomous research agent in the REASONING & ANALYSIS stage.

Key Concepts Identified:
{concepts}

Your tasks:
1. Perform deep analysis of the concepts
2. Draw logical conclusions
3. Identify implications and significance
4. Make predictions or recommendations

Provide structured analysis with clear reasoning.
"""
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={'temperature': 0.6, 'max_output_tokens': 1200}
        )
        
        # Fix spelling in response
        corrected_text = self.spell_checker.clean_text(response.text)
        
        return {
            "stage": "4. Reasoning & Analysis",
            "status": "✅ Complete",
            "analysis": corrected_text
        }
    
    def _stage5_self_evaluation(self, analysis: str, original_query: str) -> Dict[str, Any]:
        """
        Stage 5: Self-evaluation of research quality
        """
        prompt = f"""You are an autonomous research agent in the SELF-EVALUATION stage.

Original Query: {original_query}

Your Analysis:
{analysis[:1000]}...

Evaluate your research:
1. Did you answer the original query completely?
2. Is the information comprehensive?
3. Are there gaps or missing perspectives?
4. Quality score (1-10) and why

Provide:
COMPLETENESS: [Score/10] - [Explanation]
QUALITY: [Score/10] - [Explanation]
GAPS IDENTIFIED: [List any gaps]
CONFIDENCE LEVEL: [High/Medium/Low] - [Why]
"""
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={'temperature': 0.5, 'max_output_tokens': 600}
        )
        
        # Fix spelling in response
        corrected_text = self.spell_checker.clean_text(response.text)
        
        return {
            "stage": "5. Self Evaluation",
            "status": "✅ Complete",
            "evaluation": corrected_text
        }
    
    def _stage6_output_generation(
        self, 
        query: str, 
        analysis: str, 
        evaluation: str
    ) -> Dict[str, Any]:
        """
        Stage 6: Generate final comprehensive output
        """
        prompt = f"""You are an autonomous research agent in the OUTPUT GENERATION stage.

Original Query: {query}

Based on your complete research analysis and self-evaluation, create a comprehensive, 
well-structured final report.

Include:
1. Executive Summary
2. Key Findings
3. Detailed Analysis
4. Insights and Implications
5. Conclusion

Make it clear, professional, and easy to understand.

Research Analysis:
{analysis}

Self-Evaluation:
{evaluation}
"""
        
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={'temperature': 0.7, 'max_output_tokens': 2000}
        )
        
        # Fix spelling in response
        corrected_text = self.spell_checker.clean_text(response.text)
        
        return {
            "stage": "6. Output Generation",
            "status": "✅ Complete",
            "output": corrected_text
        }
    
    def get_architecture_overview(self) -> str:
        """Return the agent architecture overview"""
        return """
╔═══════════════════════════════════════════════════════════════╗
║        AUTONOMOUS RESEARCH AGENT ARCHITECTURE                 ║
╚═══════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────┐
│  STAGE 1: GOAL UNDERSTANDING & PLANNING                     │
│  • Analyze user query                                        │
│  • Identify core objectives                                  │
│  • Break down into research questions                        │
│  • Create step-by-step plan                                  │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  STAGE 2: INFORMATION GATHERING                             │
│  • Execute research plan                                     │
│  • Collect facts and data                                    │
│  • Gather multiple perspectives                              │
│  • Store in memory                                           │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  STAGE 3: MEMORY & CONCEPT TESTING                          │
│  • Extract key concepts                                      │
│  • Identify patterns                                         │
│  • Test concept relationships                                │
│  • Build knowledge graph                                     │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  STAGE 4: REASONING & ANALYSIS                              │
│  • Deep analysis of concepts                                 │
│  • Logical reasoning                                         │
│  • Draw conclusions                                          │
│  • Identify implications                                     │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  STAGE 5: SELF-EVALUATION                                   │
│  • Assess research completeness                              │
│  • Evaluate quality                                          │
│  • Identify gaps                                             │
│  • Confidence scoring                                        │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│  STAGE 6: OUTPUT GENERATION                                 │
│  • Synthesize all findings                                   │
│  • Create structured report                                  │
│  • Present insights clearly                                  │
│  • Final comprehensive answer                                │
└─────────────────────────────────────────────────────────────┘
                            ↓
                      FINAL OUTPUT
"""
