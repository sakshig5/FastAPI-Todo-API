# Todo API

A RESTful Todo API built with FastAPI, Pydantic, and SQLAlchemy.

## Setup

1. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` (already configured locally):
   ```powershell
   Copy-Item .env.example .env
   ```

## Run the Server

```powershell
uvicorn Todo.main:app --reload
```

Interactive API docs will be available at:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
