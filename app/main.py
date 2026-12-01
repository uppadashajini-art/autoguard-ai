
import logging

from fastapi import FastAPI, HTTPException

from app.schemas import (
    AnalysisRequest,
    AnalysisResponse,
    TechnologyComparisonRequest
)

from app.risk_engine import assess_criticality

from app.ai_service import (
    generate_analysis,
    generate_technology_comparison
)


# Configure logging to display actual errors in the terminal
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="AutoGuard AI",
    description="AI Automation Risk Advisor",
    version="2.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AutoGuard AI",
        "status": "Running",
        "version": "2.0.0"
    }


# AI Risk Analysis endpoint
@app.post("/analyze", response_model=AnalysisResponse)
def analyze_task(request: AnalysisRequest):

    try:
        # Step 1: Assess task criticality
        result = assess_criticality(
            request.domain,
            request.task
        )

        # Step 2: Validate technology
        if request.technology.lower() != "ai":
            raise HTTPException(
                status_code=400,
                detail="Only AI analysis is supported currently"
            )

        # Step 3: Generate AI recommendation
        recommendation = generate_analysis(
            request.task,
            request.domain,
            result["criticality"]
        )

        # Step 4: Return structured response
        return AnalysisResponse(
            criticality=result["criticality"],
            human_approval=result["human_approval"],
            automation_level=result["automation_level"],
            recommendation=recommendation
        )

    except HTTPException:
        raise

    except Exception:
        # Log actual error in terminal
        logger.exception("AI analysis failed")

        raise HTTPException(
            status_code=503,
            detail="Analysis service temporarily unavailable. Please try again."
        )


# AI vs Quantum Technology Comparison endpoint
@app.post("/compare-technology")
def compare_technology(request: TechnologyComparisonRequest):

    try:
        return generate_technology_comparison(
            request.task
        )

    except Exception:
        # Log actual error in terminal
        logger.exception("Technology comparison failed")

        raise HTTPException(
            status_code=503,
            detail="Comparison service temporarily unavailable. Please try again."
        )
