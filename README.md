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