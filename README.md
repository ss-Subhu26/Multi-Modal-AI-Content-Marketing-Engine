# Multi-Modal AI Content Marketing Engine

This project generates marketing campaign assets from one idea.

## Features
- Blog post generation
- Tweet variants
- Instagram caption
- Newsletter content
- SEO title, description, and keywords
- AI-generated promotional images
- Background processing using Celery + Redis
- Simple frontend dashboard

## Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Add your OpenAI API key inside `.env`.

Run Redis using Docker:

```bash
docker run -p 6379:6379 redis
```

Run FastAPI:

```bash
uvicorn app.main:app --reload
```

Run Celery Worker:

```bash
celery -A app.celery_worker.celery_app worker --loglevel=info --pool=solo
```

## Frontend Setup

Open `frontend/index.html` directly in browser.

## API Endpoints

POST `/generate-campaign`

GET `/task-status/{task_id}`
