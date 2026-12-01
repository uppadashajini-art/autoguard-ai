# AutoGuard AI

## Overview
AutoGuard AI is an AI-powered automation risk assessment
and technology comparison system.

It evaluates automation tasks based on their criticality
and recommends suitable levels of human supervision.

## Features

- Low, medium, and high criticality assessment
- E-commerce automation analysis
- Medical automation safety assessment
- Human approval recommendations
- AI vs Quantum Computing comparison
- Structured AI responses using LangChain
- Input validation using Pydantic
- REST API using FastAPI

## Technology Stack

- Python
- FastAPI
- Google Gemini
- LangChain
- Pydantic
- Pytest

## Installation

Clone the repository:

    git clone https://github.com/uppadashajini-art/autoguard-ai.git

Navigate to the backend folder:

    cd autoguard-ai/backend

Create a virtual environment:

    python -m venv venv

Activate it:

    venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

## Environment Variables

Create a .env file and add:

    GOOGLE_API_KEY=your_api_key_here

Never commit your actual .env file.

## Run the Application

    uvicorn app.main:app --reload

Open the API documentation:

    http://127.0.0.1:8000/docs

## API Endpoints

### POST /analyze
Analyzes automation feasibility, risks, benefits,
mitigations, and human oversight.

### POST /compare-technology
Compares AI and Quantum Computing across
low, medium, and high criticality.

## Run Tests

    pytest -v

## Safety

High-criticality medical automation is treated as
human-supervised decision support. The system does
not replace qualified medical professionals.