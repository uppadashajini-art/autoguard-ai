
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.schemas import TaskAnalysis
from app.schemas import TechnologyComparisonResponse

# Load .env from the backend folder
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_ai_model():
    """Initialize Google Gemini model."""

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY is missing. Check your .env file."
        )

    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-2.5-flash"
    )

    model = ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0.2
    )

    return model


def generate_analysis(task, domain, criticality):

    model = get_ai_model()

    structured_model = model.with_structured_output(
        TaskAnalysis
    )

    if criticality == "HIGH":

        safety_instructions = """
        HIGH CRITICALITY MEDICAL SAFETY RULES:

        1. AI must only support qualified medical professionals.
        2. Never independently diagnose a patient.
        3. Never prescribe or change medication.
        4. Never independently recommend surgery or treatment.
        5. Emergency decisions must be handled by qualified
           healthcare professionals.
        6. Protect patient confidentiality and medical data.
        7. Clearly communicate uncertainty and limitations.
        8. Human professionals retain final decision authority.

        Discuss both the benefits and limitations of medical AI.
        """

    else:

        safety_instructions = """
        Follow appropriate automation safety practices.
        Identify risks, biases, privacy concerns and safeguards.
        """

    prompt = f"""
    You are an AI Automation Risk Advisor.

    Analyze the following task:

    Task: {task}
    Domain: {domain}
    Criticality: {criticality}

    {safety_instructions}

    Provide:

    1. Automation feasibility.
    2. Exactly five advantages.
    3. Exactly five disadvantages.
    4. Exactly five potential risks.
    5. Exactly five mitigation strategies.
    6. Human oversight recommendations.

    Be realistic, technically accurate and specific.

    Do not invent statistics or medical facts.
    Return output matching the required schema.
    """

    result = structured_model.invoke(prompt)

    # Validate the structured response
    if isinstance(result, dict):
        result = TaskAnalysis.model_validate(result)

    if not (
        len(result.pros) == 5
        and len(result.cons) == 5
        and len(result.risks) == 5
        and len(result.mitigations) == 5
    ):
        raise ValueError("Invalid structured AI response")

    return result
def generate_technology_comparison(task):

    model = get_ai_model()

    structured_model = model.with_structured_output(
        TechnologyComparisonResponse
    )

    prompt = f"""
    You are an expert in Artificial Intelligence
    and Quantum Computing.

    Analyze the following task:

    {task}

    Compare AI and Quantum Computing across
    three criticality levels.

    CATEGORY 1: LOW CRITICALITY

    Examples:
    Text summarization, document classification,
    simple scheduling and data organization.

    CATEGORY 2: MEDIUM CRITICALITY

    Examples:
    Ecommerce recommendations, inventory
    optimization, fraud detection and financial
    forecasting.

    CATEGORY 3: HIGH CRITICALITY

    Examples:
    Medical decision support, clinical data
    analysis and safety-critical operations.

    FOR EACH CATEGORY:

    1. Explain automation feasibility.
    2. Provide exactly FIVE comparison points.
    3. Compare AI and Quantum Computing for each point.
    4. Explain practical advantages and limitations.
    5. Identify exactly FIVE risks.
    6. Give a practical recommendation.

    IMPORTANT TECHNICAL RULES:

    - AI is currently more practical for most
      everyday automation applications.
    - Quantum computing is an emerging technology.
    - Do not claim quantum computers are universally
      faster than classical computers.
    - Explain hardware noise and error correction.
    - Explain that quantum advantage is problem-specific.
    - Do not claim quantum computing replaces AI.
    - High-criticality medical decisions must retain
      qualified human supervision.
    - Do not recommend quantum computing as a
      replacement for validated clinical systems.

    Distinguish current capabilities from future
    research possibilities.

    Return the result using the required schema.
    """

    result = structured_model.invoke(prompt)

    categories = [
        result.low_criticality,
        result.medium_criticality,
        result.high_criticality
    ]

    for category in categories:

        if len(category.comparisons) != 5:
            raise ValueError(
                "Expected exactly five comparison points"
            )

        if len(category.risks) != 5:
            raise ValueError(
                "Expected exactly five risks"
            )

    return result
