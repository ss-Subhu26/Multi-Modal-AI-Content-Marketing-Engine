from celery import Celery
from app.config import REDIS_URL
from app.ai_services import generate_text_assets, generate_image_assets

celery_app = Celery(
    "ai_marketing_tasks",
    broker=REDIS_URL,
    backend=REDIS_URL
)


@celery_app.task
def generate_campaign_task(idea, brand_tone, target_audience):
    text_assets = generate_text_assets(
        idea,
        brand_tone,
        target_audience
    )

    image_prompt = f"""
    Marketing campaign image for {idea}.
    Brand tone: {brand_tone}.
    Target audience: {target_audience}.
    High quality, modern, professional.
    """

    image_assets = generate_image_assets(image_prompt)

    return {
        "text_assets": text_assets,
        "image_assets": image_assets
    }