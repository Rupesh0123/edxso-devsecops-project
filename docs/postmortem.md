# Blameless Incident Postmortem – Video Generation Failure

## 1. Incident Summary

A fictional Friday frontend deployment caused video-generation requests to fail. Users continued to lose credits despite unsuccessful generations.

## 2. Business Impact

- 312 video generations failed.
- Credits were deducted without successful generation.
- Users experienced service disruption.
- Customer trust and confidence were affected.
- All affected users require credit reconciliation and refunds.

## 3. Incident Timeline (IST)

| Time | Event |
|---|---|
| 10:05 | Frontend manually deployed on Friday. |
| 10:20 | Signup worked, but Generate Video failed. |
| 12:40 | First customer complaint received through WhatsApp. |
| 13:30 | Incorrect localhost API endpoint discovered. |
| 14:10 | Previous frontend version restored. |

## 4. Root Cause

The frontend used an incorrect API endpoint:
http://localhost:8000/api

The application also lacked reliable asynchronous processing and credit reconciliation. Failed generations could result in credit deductions without successful output.

## 5. Detection Gap

- No alert for abnormal job failure rates.
- No alert for unexpected credit deductions.
- No automated frontend deployment validation.
- Customer complaints were the first indication of the incident.

## 6. Corrective Actions

| Action | Priority | Owner |
|---|---|---|
| Implement background job processing | Critical | Backend |
| Add credit reconciliation and refunds | Critical | Backend |
| Add automated frontend deployment | High | DevOps |
| Validate API endpoint configuration | High | Frontend |
| Add API and worker monitoring | High | DevOps |
| Configure job failure alerts | High | Monitoring |
| Implement deployment rollback | Medium | DevOps |
| Add automated integration tests | High | QA |

## 7. Customer Remediation

- Identify all affected users.
- Identify the 312 failed generations.
- Reconcile credit transactions.
- Refund improperly deducted credits.
- Notify affected customers.
- Verify that corrected balances are visible.

## 8. Prevention Measures

- Use CI/CD pipelines.
- Require automated tests before deployment.
- Use environment-specific API configuration.
- Process long-running jobs asynchronously.
- Deduct credits only after successful generation.
- Use monitoring and actionable alerts.
- Maintain deployment rollback procedures.

## 9. Lessons Learned

The incident resulted from gaps in deployment controls, application architecture and monitoring. The review focuses on improving systems and processes rather than assigning individual blame.

## 10. Follow-up Review

Review corrective actions weekly until completion. Validate deployment tests, credit reconciliation and monitoring alerts before closing the incident.
