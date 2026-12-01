# 🛡️ AutoGuard AI
### Intelligent Automation Risk Assessment

AutoGuard AI is an intelligent automation risk assessment application that evaluates the risks of automating tasks across different domains. It identifies automation criticality, recommends human supervision, and compares Artificial Intelligence (AI) with Quantum Computing.

## 🚀 Features

- **Automation Risk Assessment** – Analyze automation tasks across different domains.
- **Criticality Classification** – Classify tasks as Low, Medium, or High risk.
- **Human Approval Recommendations** – Identify when human supervision is required.
- **AI vs Quantum Comparison** – Compare AI and Quantum Computing for automation tasks.
- **Google Gemini Integration** – Generate AI-powered analysis.
- **Fallback Analysis** – Provide analysis when AI services are unavailable.
- **Input Validation** – Validate requests using Pydantic.
- **Automated Testing** – Verify application functionality and security.

## 🛠️ Technologies Used

- Python
- FastAPI
- Google Gemini
- LangChain
- Pydantic
- Pytest
- HTTPX

## 📂 Project Structure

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
    ├── .env.example
    ├── .gitignore
    ├── pytest.ini
    ├── requirements.txt
    ├── requirements-dev.txt
    ├── project_structure.txt
    └── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/uppadashajini-art/autoguard-ai.git
```

### Step 2: Open the Backend Folder

```bash
cd autoguard-ai/backend
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## 🔑 Environment Configuration

Create a `.env` file inside the backend folder.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

**Important:** Keep your API key private. Never upload your `.env` file to GitHub.

## ▶️ Run the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

Open the API documentation in your browser:

http://127.0.0.1:8000/docs

## 🧪 Testing

Run all automated tests:

```bash
pytest -v
```

The test suite covers:

- API functionality
- Automation risk assessment
- AI service behavior
- Fallback functionality
- Input validation
- Security checks
- Technology comparison schemas
- Integration testing

## 🎯 Project Objective

The main objective of AutoGuard AI is to make automation safer and more responsible by identifying potential risks, evaluating criticality, and recommending appropriate human supervision.

## 👩‍💻 Author

**Shajini Uppada**

GitHub: https://github.com/uppadashajini-art

Project Repository: https://github.com/uppadashajini-art/autoguard-ai

---

### 🛡️ AutoGuard AI
**Building Safer and Smarter Automation.**