
import logging

from fastapi import FastAPI, HTTPException

from app.schemas import (
    AnalysisRequest,
    AnalysisResponse,
    TechnologyComparisonRequest,
    TechnologyComparisonResponse,
)

from app.risk_engine import assess_criticality

from app.ai_service import (
    generate_analysis,
    generate_technology_comparison,
    AIServiceError,
    AIConfigurationError,
)

from app.fallback_service import (
    generate_fallback_analysis,
    generate_fallback_comparison,
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="AutoGuard AI",
    description=(
        "AI-powered automation risk assessment and "
        "technology comparison platform."
    ),
    version="3.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


@app.get("/", tags=["General"])
def home():
    return {
        "message": "Welcome to AutoGuard AI",
        "status": "Running",
        "version": app.version
    }


@app.get("/health", tags=["General"])
def health_check():
    return {
        "status": "healthy",
        "application": "AutoGuard AI"
    }


@app.post(
    "/analyze",
    response_model=AnalysisResponse,
    tags=["Risk Analysis"]
)
def analyze_task(request: AnalysisRequest):

    if request.technology.strip().lower() != "ai":
        raise HTTPException(
            status_code=400,
            detail="Only AI analysis is supported currently."
        )

    try:
        risk_result = assess_criticality(
            request.domain,
            request.task
        )

        try:
            recommendation = generate_analysis(
                request.task,
                request.domain,
                risk_result["criticality"]
            )

            analysis_source = "gemini"
            fallback_used = False

        except (AIServiceError, AIConfigurationError):
            logger.warning(
                "Gemini unavailable; using rule-based risk fallback."
            )

            recommendation = generate_fallback_analysis(
                request.task,
                request.domain,
                risk_result["criticality"]
            )

            analysis_source = "rule_based"
            fallback_used = True

        return AnalysisResponse(
            criticality=risk_result["criticality"],
            human_approval=risk_result["human_approval"],
            automation_level=risk_result["automation_level"],
            recommendation=recommendation,
            analysis_source=analysis_source,
            fallback_used=fallback_used,
        )

    except HTTPException:
        raise

    except Exception:
        logger.exception("Unexpected analysis failure")

        raise HTTPException(
            status_code=503,
            detail="Analysis service temporarily unavailable."
        )


@app.post(
    "/compare-technology",
    response_model=TechnologyComparisonResponse,
    tags=["Technology Comparison"]
)
def compare_technology(request: TechnologyComparisonRequest):

    try:
        try:
            result = generate_technology_comparison(
                request.task
            )

            analysis_source = "gemini"
            fallback_used = False

        except (AIServiceError, AIConfigurationError):
            logger.warning(
                "Gemini unavailable; using rule-based comparison fallback."
            )

            result = generate_fallback_comparison(
                request.task
            )

            analysis_source = "rule_based"
            fallback_used = True

        return TechnologyComparisonResponse(
            **result.model_dump(),
            analysis_source=analysis_source,
            fallback_used=fallback_used,
        )

    except Exception:
        logger.exception("Unexpected comparison failure")

        raise HTTPException(
            status_code=503,
            detail="Comparison service temporarily unavailable."
        )
