# EDXSO DevSecOps Assignment

## Project Overview
A secure video-generation API with asynchronous background job processing.

## Technology Stack
- Python and FastAPI
- PostgreSQL
- Redis
- Celery
- Docker and Docker Compose
- AWS EC2

## Architecture
See [Architecture Documentation](docs/architecture.md).

## Main Features
- User registration and authentication
- Password hashing
- JWT-based authentication
- Background job processing
- Job status tracking
- Credit reservation and transaction records
- Docker-based deployment

## Project Structure
- app/: Application source code
- tests/: Automated tests
- monitoring/: Monitoring configuration
- security/: Security assessment
- load-test/: Load testing
- docs/: Documentation
- evidence/: Assignment evidence

## Local Deployment
1. Copy `.env.example` to `.env`.
2. Configure environment variables.
3. Run `docker compose build`.
4. Run `docker compose up -d`.
5. Check `http://localhost:8000/health`.

## Security
Secrets are stored in environment variables and must not be committed to GitHub.

## AI Assistance
AI assistance was used during development and documentation.
