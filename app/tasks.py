import os
import time
import random

from celery import Celery
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import User, VideoJob, CreditTransaction

celery_app = Celery(
    "edxso",
    broker=os.getenv("REDIS_URL", "redis://redis:6379/0"),
    backend=os.getenv("REDIS_URL", "redis://redis:6379/0")
)


@celery_app.task(bind=True, max_retries=2)
def generate_video(self, job_id: str, prompt: str):

    db: Session = SessionLocal()

    try:
        job = db.get(VideoJob, job_id)

        if not job:
            return {"status": "not_found"}

        if job.status == "completed":
            return {"status": "completed", "job_id": job_id}

        if job.status == "failed":
            return {"status": "failed", "job_id": job_id}

        job.status = "processing"
        db.commit()

        time.sleep(random.randint(30, 90))

        job = db.get(VideoJob, job_id)
        user = db.scalar(
            select(User)
            .where(User.id == job.user_id)
            .with_for_update()
        )

        if job.status != "processing":
            return {"status": job.status, "job_id": job_id}

        user.reserved_credits -= 1
        user.credits -= 1
        job.status = "completed"

        db.add(CreditTransaction(
            user_id=user.id,
            job_id=job.id,
            amount=-1,
            transaction_type="completed"
        ))

        db.commit()

        return {
            "status": "completed",
            "job_id": job_id,
            "message": "Video generation simulation completed"
        }

    except Exception as exc:
        db.rollback()
        raise self.retry(exc=exc, countdown=5)

    finally:
        db.close()
