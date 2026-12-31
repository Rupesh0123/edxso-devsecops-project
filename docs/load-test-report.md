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

## Actual k6 Test Results

- Test environment: AWS EC2 Ubuntu, Docker Compose
- Endpoint tested: GET /health
- Virtual users: 50
- Duration: 60 seconds
- Total requests: 3,000
- Throughput: 49.78 requests/second
- Average response time: 2.91 ms
- Median response time: 1.75 ms
- 90th percentile: 3.65 ms
- 95th percentile: 7.12 ms
- Maximum response time: 61.81 ms
- Failed requests: 0%
- Successful checks: 100%

### Analysis

The health endpoint handled 50 concurrent virtual users for 60 seconds.
All 3,000 checks passed with no failed requests.

### Limitations

This test measured the health endpoint only. It did not measure authenticated video-generation requests, queue throughput, or worker processing performance.

