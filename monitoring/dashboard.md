# EDXSO Application Monitoring Dashboard

Monitoring tool: Prometheus

Scrape interval: 15 seconds

## Dashboard Metrics

### 1. Application Availability
```promql
up{job="fastapi"}
