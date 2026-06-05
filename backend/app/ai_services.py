import json
from urllib.parse import quote
from groq import Groq
from app.config import GROQ_API_KEY

groq_client = Groq(api_key=GROQ_API_KEY)


def generate_text_assets(idea, brand_tone, target_audience):
    prompt = f"""
Generate marketing campaign content.

Campaign Idea: {idea}
Brand Tone: {brand_tone}
Target Audience: {target_audience}

Return ONLY valid JSON.
No markdown. No explanation.

Use this exact format:
{{
  "blog_post": "short blog post",
  "tweets": ["tweet 1", "tweet 2", "tweet 3"],
  "instagram_caption": "instagram caption",
  "newsletter": "newsletter content",
  "seo_title": "seo title",
  "seo_description": "seo description",
  "seo_keywords": ["keyword1", "keyword2", "keyword3", "keyword4", "keyword5"]
}}
"""

    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a JSON API. Return only valid JSON."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4,
        response_format={"type": "json_object"}
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("Groq returned empty response")

    return json.loads(content)


def generate_image_assets(image_prompt):
    safe_prompt = quote(image_prompt)

    return [
        f"https://image.pollinations.ai/prompt/{safe_prompt}?width=512&height=512&seed=1",
        f"https://image.pollinations.ai/prompt/{safe_prompt}?width=512&height=512&seed=2"
    ]