# Incident Postmortem – Video Generation Failure

## 1. Incident Summary
A fictional production deployment caused video-generation requests to fail while users continued to lose credits.

## 2. Business Impact
- 312 video generations failed.
- Credits were deducted without successful generation.
- Users experienced service disruption.
- Customer trust was affected.

## 3. Incident Timeline
| Time (IST) | Event |
|---|---|
| 10:05 | Frontend manually deployed on Friday |
| 10:20 | Generate Video started failing |
| 12:40 | First WhatsApp complaint received |
| 13:30 | Frontend found calling localhost API |
| 14:10 | Previous frontend version restored |

## 4. Root Cause
The frontend contained an incorrect API endpoint configuration. The synchronous generation flow also lacked reliable failure handling and credit reconciliation.

## 5. Detection Gap
There were no effective alerts for job failures, API errors or abnormal credit deductions.

## 6. Corrective Actions

| Action | Priority | Owner |
|---|---|---|
| Use background job processing | High | DevOps |
| Add credit reconciliation | High | Backend |
| Add automated deployment | High | DevOps |
| Add API health monitoring | High | DevOps |
| Add failure alerts | Medium | Monitoring |
| Add deployment rollback procedure | Medium | DevOps |

## 7. User Remediation
Identify affected users, reconcile failed jobs, and refund improperly deducted credits.

## 8. Prevention
Use CI/CD, automated tests, monitoring, structured logs and controlled deployment approvals.

## 9. Learning
The incident was caused by gaps in system design and deployment controls, not individual negligence.
