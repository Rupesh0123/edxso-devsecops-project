# Security Findings Register

| ID | Asset | Finding | Severity | Business Impact | Fix | Status |
|---|---|---|---|---|---|---|
| SEC-001 | API | Missing authentication | High | Unauthorized access | Enforce JWT authentication | To verify |
| SEC-002 | API | Missing rate limiting | Medium | API abuse and excessive requests | Add rate limiting | Open |
| SEC-003 | Database | Excessive database permissions | High | Unauthorized data modification | Apply least privilege | To verify |
| SEC-004 | Configuration | Secrets exposed in repository | Critical | Credential compromise | Use environment variables and secret scanning | To verify |
| SEC-005 | Job API | Cross-user job access risk | High | Exposure of another user's job data | Enforce user ownership checks | To verify |

## Assessment Notes

These are initial assessment items, not confirmed vulnerabilities.
Each finding must be tested against the project.
Record evidence, remediation and retest results before submission.
