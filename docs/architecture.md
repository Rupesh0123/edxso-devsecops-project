# EDXSO DevSecOps Architecture

```mermaid
flowchart TD
    A[User / Frontend] --> B[FastAPI Application]
    B --> C[PostgreSQL Database]
    B --> D[Redis Queue]
    D --> E[Celery Worker]
    E --> C
    B --> F[Monitoring and Logs]
    E --> F
