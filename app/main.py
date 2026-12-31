import uuid

from fastapi import FastAPI, Depends, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.database import Base, engine, get_db
from app.models import User, VideoJob, CreditTransaction
from app.schemas import UserRegister, UserLogin, GenerateRequest
from app.auth import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)
from app.tasks import generate_video

app = FastAPI(
    title="EDXSO Video Generation API",
    description="DevSecOps assignment application",
    version="1.0.0"
)


Instrumentator().instrument(app).expose(app)

security = HTTPBearer()

Base.metadata.create_all(bind=engine)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    user_id = decode_access_token(credentials.credentials)

    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = db.get(User, user_id)

    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user


@app.get("/")
def home():
    return {
        "message": "EDXSO Video Generation Application",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/register")
def register(data: UserRegister, db: Session = Depends(get_db)):
    user = User(
        email=data.email.lower(),
        password_hash=hash_password(data.password)
    )

    db.add(user)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email already registered")

    return {"message": "Registration successful"}


@app.post("/api/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = db.scalar(
        select(User).where(User.email == data.email.lower())
    )

    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    return {
        "access_token": create_access_token(user.id),
        "token_type": "bearer"
    }


@app.get("/api/me")
def my_account(user: User = Depends(get_current_user)):
    return {
        "email": user.email,
        "available_credits": user.credits - user.reserved_credits,
        "reserved_credits": user.reserved_credits
    }


@app.post("/api/generate")
def create_generation(
    data: GenerateRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        locked_user = db.scalar(
            select(User)
            .where(User.id == user.id)
            .with_for_update()
        )

        existing_job = db.scalar(
            select(VideoJob).where(
                VideoJob.user_id == user.id,
                VideoJob.idempotency_key == data.idempotency_key
            )
        )

        if existing_job:
            db.rollback()
            return {
                "job_id": existing_job.id,
                "status": existing_job.status,
                "message": "Existing request returned"
            }

        if locked_user.credits - locked_user.reserved_credits < 1:
            db.rollback()
            raise HTTPException(status_code=400, detail="Insufficient credits")

        job = VideoJob(
            user_id=user.id,
            prompt=data.prompt,
            idempotency_key=data.idempotency_key,
            status="queued"
        )

        locked_user.reserved_credits += 1
        db.add(job)
        db.flush()

        db.add(CreditTransaction(
            user_id=user.id,
            job_id=job.id,
            amount=0,
            transaction_type="reserved"
        ))

        db.commit()

        try:
            task = generate_video.delay(job.id, data.prompt)
            job.celery_task_id = task.id
            db.commit()
        except Exception:
            db.rollback()
            raise

        return {
            "job_id": job.id,
            "status": "queued",
            "message": "Video generation request accepted"
        }

    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=503,
            detail="Unable to submit generation request"
        )


@app.get("/api/jobs/{job_id}")
def get_job(
    job_id: str,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    job = db.scalar(
        select(VideoJob).where(
            VideoJob.id == job_id,
            VideoJob.user_id == user.id
        )
    )

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "job_id": job.id,
        "status": job.status,
        "prompt": job.prompt
    }
