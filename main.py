from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from urllib.parse import urlparse

app = FastAPI(
    title="OzvBegir Aparat API",
    version="1.0.0"
)


class FollowRequest(BaseModel):
    channel_url: str


@app.get("/")
def home():
    return {
        "service": "OzvBegir Aparat",
        "status": "online"
    }


@app.get("/health")
def health():
    return {
        "ok": True,
        "message": "سرویس فعال است"
    }


@app.post("/v1/follow-intents")
def create_follow_intent(data: FollowRequest):
    url = data.channel_url.strip()

    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        raise HTTPException(
            status_code=400,
            detail="لینک معتبر نیست"
        )

    host = (parsed.hostname or "").lower()

    if host not in ("aparat.com", "www.aparat.com"):
        raise HTTPException(
            status_code=400,
            detail="لینک باید متعلق به آپارات باشد"
        )

    if not parsed.path.strip("/"):
        raise HTTPException(
            status_code=400,
            detail="لینک کانال مشخص نشده است"
        )

    return {
        "ok": True,
        "status": "awaiting_user_confirmation",
        "channel_url": url,
        "message": "برای دنبال‌کردن، تأیید کاربر در آپارات لازم است.",
        "reward_eligible": False
    }
