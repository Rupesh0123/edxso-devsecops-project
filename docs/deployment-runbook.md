# Deployment and Rollback Runbook

## Deployment

1. Connect to the Ubuntu EC2 instance.
2. Navigate to the project directory.
3. Pull the latest approved GitHub changes.
4. Validate Docker Compose configuration.
5. Build the application images.
6. Start the services.
7. Verify application and worker health.

Commands:

```bash
docker compose config --quiet
docker compose build
docker compose up -d
docker compose ps
docker compose logs --tail=50 app
docker compose logs --tail=50 worker
