# Security Incident Response Runbook

## 1. Detect
- Review application logs.
- Check Prometheus alerts.
- Identify unusual API traffic and authentication failures.

## 2. Triage
- Identify affected service and users.
- Check timestamps, request IDs and job IDs.
- Assess severity and business impact.

## 3. Contain
- Restrict suspicious API access.
- Disable compromised credentials.
- Isolate affected services if necessary.

## 4. Investigate
- Preserve application and container logs.
- Review recent deployments.
- Check dependency and image scan results.

## 5. Recover
- Fix the vulnerability.
- Deploy the verified fix.
- Confirm application health.

## 6. Communicate
- Notify affected stakeholders.
- Document impact and remediation.
- Record lessons learned.
