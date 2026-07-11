# 🧠 Brain Study Backend

Brain Study is an AI-powered learning platform that transforms study materials into personalized learning experiences.

## 🚀 Tech Stack

- FastAPI
- SQLAlchemy 2.x
- Pydantic v2
- SQLite (Development)
- PostgreSQL (Production)
- Groq API
- JWT Authentication

## 📁 Project Structure

```
backend/
├── app/
├── tests/
├── .env
├── README.md
├── requirements.txt
└── pyproject.toml
```

## ▶️ Run Development Server

```bash
uvicorn app.main:app --reload
```

## 📖 API Documentation

Once running:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
