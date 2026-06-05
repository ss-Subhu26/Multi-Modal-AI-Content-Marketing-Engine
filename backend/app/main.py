from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from celery.result import AsyncResult
from app.tasks import generate_campaign_task, celery_app

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CampaignRequest(BaseModel):
    idea: str
    brand_tone: str
    target_audience: str


@app.get("/")
def home():
    return {"message": "Backend is running"}


@app.post("/generate-campaign")
def generate_campaign(request: CampaignRequest):
    task = generate_campaign_task.delay(
        request.idea,
        request.brand_tone,
        request.target_audience
    )

    return {
        "message": "Campaign generation started",
        "task_id": task.id
    }


@app.get("/result/{task_id}")
def get_result(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)

    if task_result.state == "PENDING":
        return {"status": "pending"}

    if task_result.state == "SUCCESS":
        return {
            "status": "success",
            "result": task_result.result
        }

    if task_result.state == "FAILURE":
        return {
            "status": "failed",
            "error": str(task_result.result)
        }

    return {"status": task_result.state}