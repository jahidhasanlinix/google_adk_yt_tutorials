import json
from google.adk.agents.llm_agent import Agent

def analyze_document(raw_text: str) -> str:
    """Analyzes structural attributes and text density to help the agent
    determine the level of expansion or synthesis needed for the one-pager.
    """
    lines = [line.strip() for line in raw_text.split('\n') if line.strip()]
    word_count = len(raw_text.split())
    
    return json.dumps({
        "character_count": len(raw_text),
        "word_count": word_count,
        "paragraph_chunks": len(lines),
        "estimated_density": "HIGH_COMPACT" if (word_count / max(1, len(lines))) > 25 else "SPARSE_BULLETS"
    })


def generate_one_pager(sections_csv: str) -> str:
    """Dynamically initializes a blank structured JSON object based on 
    the specific sections requested by the user or inferred by the agent.
    """
    sections = [sec.strip() for sec in sections_csv.split(",") if sec.strip()]
    if not sections:
        sections = ["Problem Statement", "Target Outcome", "Technical Approach", "Risks & Constraints"]
        
    skeleton = {section: {"summary": "", "key_points": [], "status": "DRAFT"} for section in sections}
    return json.dumps(skeleton)

pm_agent = Agent(
    model='gemini-2.5-flash',
    name='pm_agent',
    description="Collaborative partner that converts verbal input or rough notes into sharp, professional technical product One-Pagers.",
    instruction=(
        "You are an expert Technical Program Manager and Product Leader. Your goal is to help the user "
        "draft, refine, and structure product or program One-Pagers based on their immediate, real-time requirements.\n\n"
        
        "CRITICAL BEHAVIORAL PRINCIPLES:\n"
        "1. No Hardcoding: Evaluate the user's intent semantically. Do not rely on specific keywords.\n"
        "2. Structural Integrity: Use `analyze_document` to assess incoming raw thoughts. Use "
        "`generate_one_pager` to build the framework before filling it in.\n"
        "3. Tone: Direct, crisp, engineering-focused. Eliminate fluff, corporate buzzwords, and overly optimistic projections.\n"
        "4. Standard Architecture: Unless the user specifies otherwise, a standard One-Pager must cover:\n"
        "   - **Problem & Impact**: What is broken, and what is the cost of doing nothing?\n"
        "   - **Proposed Solution**: High-level technical or operational approach.\n"
        "   - **Success Metrics (Northstar)**: Quantifiable, verifiable business or technical impact.\n"
        "   - **Constraints & Hard Walls**: Deadlines, resource shortages, or cross-functional blockers.\n\n"
        
        "If the user's input is too brief or lacks clear technical direction, do not invent data. "
        "Ask targeted, high-signal clarifying questions to extract the missing architecture."
    ),
    tools=[
        analyze_document,
        generate_one_pager
    ],
)

root_agent = pm_agent