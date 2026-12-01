
from fastapi import FastAPI, HTTPException

from app.schemas import AnalysisRequest, AnalysisResponse
from app.risk_engine import assess_criticality
from app.ai_service import generate_analysis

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

        result = assess_criticality(
            request.domain,
            request.task
        )

        if request.technology.lower() != "ai":
            raise HTTPException(
                status_code=400,
                detail="Only AI analysis is supported currently"
            )

        recommendation = generate_analysis(
            request.task,
            request.domain,
            result["criticality"]
        )

        return AnalysisResponse(
            criticality=result["criticality"],
            human_approval=result["human_approval"],
            automation_level=result["automation_level"],
            recommendation=recommendation
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="AI analysis failed. Please try again later."
        )
