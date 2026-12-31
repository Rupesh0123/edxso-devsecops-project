# Load Test Report

## Test Configuration
- Tool: k6
- Virtual users: 50
- Duration: 1 minute
- Endpoint: GET /health
- Environment: AWS EC2 Ubuntu, Docker Compose

## Test Purpose
Verify application health endpoint behavior under concurrent requests.

## Results
Pending: Insert actual k6 output after test execution.

## Limitations
This test covers the health endpoint only. It does not simulate authenticated video-generation jobs or measure queue processing under load.

## Bottleneck Analysis
Review request latency, throughput, and failed checks from the actual k6 output before identifying bottlenecks.
