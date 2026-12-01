
import logging

from fastapi import FastAPI, HTTPException

from app.schemas import AnalysisRequest, AnalysisResponse
from app.risk_engine import assess_criticality
from app.ai_service import generate_analysis
from app.schemas import TechnologyComparisonRequest
from app.ai_service import generate_technology_comparison

# Configure logging to display actual errors in the terminal
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="AutoGuard AI",
    description="AI Automation Risk Advisor",
    version="2.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AutoGuard AI",
        "status": "Running",
        "version": "2.0.0"
    }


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

    except Exception as e:
        # Print the actual error in the terminal
        logger.exception("AI analysis failed: %s", e)

        raise HTTPException(
            status_code=503,
            detail="AI analysis failed. Please try again later."
        )

@app.post("/compare-technology")
def compare_technology(
    request: TechnologyComparisonRequest
):

    try:

        result = generate_technology_comparison(
            request.task
        )

        return result

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Technology comparison service unavailable"
        )
