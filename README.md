# AutoGuard AI 🛡️

### Intelligent Automation Risk Assessment

AutoGuard AI is an AI-powered application that analyzes automation risks and compares Artificial Intelligence (AI) with Quantum Computing.

## Features

- Automation Risk Assessment
- Criticality Classification (Low, Medium, High)
- Human Approval Recommendations
- AI vs Quantum Computing Comparison
- AI-powered Analysis using Google Gemini
- Fallback Analysis Support
- Secure API Validation

## Technologies Used

- Python
- FastAPI
- Google Gemini
- LangChain
- Pydantic
- Pytest

## Project Structure

```text
autoguard-ai/
└── backend/
    ├── app/
    │   ├── __init__.py
    │   ├── main.py
    │   ├── ai_service.py
    │   ├── fallback_service.py
    │   ├── risk_engine.py
    │   ├── schemas.py
    │   │
    │   └── schemas/
    │       ├── __init__.py
    │       ├── analysis.py
    │       ├── common.py
    │       └── comparison.py
    │
    ├── tests/
    │   ├── test_ai_service.py
    │   ├── test_api.py
    │   ├── test_comparison_schema.py
    │   ├── test_fallback.py
    │   ├── test_fallback_service.py
    │   ├── test_integration.py
    │   ├── test_risk_engine.py
    │   └── test_security.py
    │
    ├── .coverage
    ├── .env
    ├── .env.example
    ├── .gitignore
    ├── pytest.ini
    ├── requirements.txt
    ├── requirements-dev.txt
    ├── project_structure.txt
    └── README.md
```

## Installation and Setup

### Step 1: Open the Backend Folder

```bash
cd backend
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Configuration

### Step 5: Configure API Key

Create a `.env` file in the backend folder.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

Keep your API key private. Never upload `.env` to GitHub.

## Run the Application

### Step 6: Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

### Step 7: Open API Documentation

Visit:

http://127.0.0.1:8000/docs

## Testing

### Step 8: Run All Tests

```bash
pytest -v
```

## Author

**Shajini Uppada**

GitHub: https://github.com/uppadashajini-art

## Project Objective

To make automation safer through intelligent risk assessment, responsible AI usage, and human supervision.

---

**AutoGuard AI – Building Safer and Smarter Automation.**