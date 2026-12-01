
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.schemas import TaskAnalysis

load_dotenv()


def get_ai_model():

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise RuntimeError("Gemini API key is missing")

    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.2
    )


def generate_analysis(task, domain, criticality):

    model = get_ai_model()

    structured_model = model.with_structured_output(
        TaskAnalysis
    )

    prompt = f"""
    You are an expert AI automation risk advisor.

    Analyze the following automation task.

    Task: {task}
    Domain: {domain}
    Criticality: {criticality}

    Requirements:

    1. Explain automation feasibility.
    2. Provide exactly five advantages.
    3. Provide exactly five disadvantages.
    4. Identify exactly five potential risks.
    5. Provide exactly five mitigation strategies.
    6. Explain the required human oversight.

    Be technically accurate and realistic.

    Do not invent statistics or legal requirements.

    For high-risk medical tasks, provide decision support
    only and require qualified medical supervision.

    Return the result using the required structured schema.
    """

    result = structured_model.invoke(prompt)

    # Enforce the requested number of points.
    if not (
        len(result.pros) == 5
        and len(result.cons) == 5
        and len(result.risks) == 5
        and len(result.mitigations) == 5
    ):
        raise ValueError("AI returned an invalid number of points")

    return result
