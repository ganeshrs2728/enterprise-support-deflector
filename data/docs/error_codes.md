# Error Codes Reference

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing Tenarai Technologies Ltd.

---

# Overview

The ganeshtesting_tenarai platform uses standard HTTP status codes together with platform-specific error codes to communicate request failures.

Every API error response contains:

- HTTP Status Code
- Platform Error Code
- Human-readable Message
- Correlation ID (when available)
- Suggested Resolution

Applications should always inspect both the HTTP status code and the platform error code when handling failures.

---

# Standard Error Response

Example

```json
{
  "error": {
    "code": "authentication_failed",
    "message": "The supplied bearer token is invalid or has expired.",
    "correlationId": "corr_82A91EF4",
    "documentation": "https://docs.ganeshtesting-tenarai.com/error_codes#authentication_failed"
  }
}
```

---

# HTTP Status Codes

| Status | Description |
|---------|-------------|
| 200 | Request Successful |
| 201 | Resource Created |
| 202 | Request Accepted |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 409 | Conflict |
| 422 | Validation Failed |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 502 | Bad Gateway |
| 503 | Service Unavailable |
| 504 | Gateway Timeout |

---

# 400 Bad Request

## Error Code

```
invalid_request
```

### Description

The request is malformed or contains invalid parameters.

### Common Causes

- Invalid JSON
- Missing required fields
- Unsupported parameter
- Incorrect data type

### Resolution

- Validate request payload.
- Ensure required fields are present.
- Verify JSON syntax.

---

# 401 Unauthorized

## Error Code

```
authentication_failed
```

### Description

Authentication credentials are missing, invalid, expired, or revoked.

### Common Causes

- Expired bearer token
- Invalid API key
- Incorrect Authorization header
- Revoked credentials

### Resolution

- Refresh OAuth token.
- Verify Authorization header.
- Generate a new API key if required.

---

# 403 Forbidden

## Error Code

```
insufficient_permissions
```

### Description

The authenticated identity does not have permission to perform the requested operation.

### Common Causes

- Missing role
- Workspace restrictions
- Policy enforcement

### Resolution

- Review assigned user role.
- Contact your Workspace Administrator.
- Verify RBAC configuration.

---

# 404 Not Found

## Error Code

```
resource_not_found
```

### Description

The requested resource does not exist or cannot be accessed.

### Common Causes

- Incorrect identifier
- Deleted resource
- Invalid endpoint

### Resolution

- Verify resource identifier.
- Confirm API endpoint.
- Check workspace ownership.

---

# 409 Conflict

## Error Code

```
resource_conflict
```

### Description

The requested operation conflicts with the current resource state.

### Common Causes

- Duplicate resource
- Existing integration
- Concurrent update

### Resolution

- Retrieve the latest resource.
- Retry after resolving the conflict.

---

# 422 Unprocessable Entity

## Error Code

```
validation_failed
```

### Description

The request format is valid, but business validation failed.

### Common Causes

- Invalid email format
- Missing mandatory values
- Business rule violation

### Resolution

Review validation errors returned in the response.

---

# 429 Too Many Requests

## Error Code

```
rate_limit_exceeded
```

### Description

The workspace has exceeded the configured API request limit.

### Common Causes

- Excessive polling
- Burst traffic
- Shared API key

### Resolution

- Honour the Retry-After header.
- Implement exponential backoff.
- Upgrade subscription if required.

Related Documentation:

API Limits.md

---

# 500 Internal Server Error

## Error Code

```
internal_server_error
```

### Description

An unexpected server error occurred while processing the request.

### Common Causes

- Application exception
- Database issue
- Dependency failure

### Resolution

Retry the request after a short delay.

If the issue persists, contact Support.

---

# 502 Bad Gateway

## Error Code

```
upstream_service_failure
```

### Description

An upstream dependency returned an unexpected response.

### Common Causes

- Third-party outage
- Load balancer issue
- Gateway timeout

### Resolution

Retry after several minutes.

---

# 503 Service Unavailable

## Error Code

```
service_unavailable
```

### Description

The requested service is temporarily unavailable.

### Common Causes

- Maintenance
- Capacity protection
- Platform incident

### Resolution

Check the Status Page before retrying.

Status Page

https://status.ganeshtesting-tenarai.com

---

# 504 Gateway Timeout

## Error Code

```
gateway_timeout
```

### Description

The request timed out while waiting for an upstream service.

### Common Causes

- Slow dependency
- Network latency
- Long-running query

### Resolution

Retry the request.

If timeouts continue, contact Enterprise Support.

---

# Platform Error Codes

| Error Code | Meaning |
|------------|---------|
| authentication_failed | Authentication unsuccessful |
| token_expired | Access token expired |
| invalid_api_key | Invalid API key |
| insufficient_permissions | User lacks required permission |
| workspace_access_denied | Workspace inaccessible |
| validation_failed | Request validation failed |
| rate_limit_exceeded | API rate limit exceeded |
| resource_not_found | Resource unavailable |
| resource_conflict | Duplicate resource |
| webhook_signature_invalid | Webhook signature validation failed |
| webhook_delivery_failed | Webhook delivery unsuccessful |
| integration_failed | Integration execution failed |
| payment_failed | Payment processing unsuccessful |
| subscription_expired | Subscription inactive |
| service_unavailable | Platform temporarily unavailable |
| internal_server_error | Unexpected platform failure |

---

# Correlation IDs

Every server-side error includes a Correlation ID.

Example

```
corr_82A91EF4
```

Include this identifier when contacting Support.

Correlation IDs allow engineers to locate server logs for your request.

---

# Error Handling Best Practices

Applications should:

- Handle HTTP errors gracefully.
- Retry only transient failures.
- Avoid retrying validation errors.
- Log Correlation IDs.
- Honour Retry-After headers.
- Avoid infinite retry loops.

---

# Errors That Should NOT Be Retried

- validation_failed
- authentication_failed
- insufficient_permissions
- resource_not_found

Retrying these errors without corrective action is unlikely to succeed.

---

# Errors Safe To Retry

- gateway_timeout
- service_unavailable
- upstream_service_failure
- rate_limit_exceeded

Use exponential backoff.

---

# Frequently Asked Questions

## Why am I receiving HTTP 401?

Your authentication credentials are invalid or expired.

---

## Why am I getting HTTP 403?

Your account does not have sufficient permissions.

---

## Why do I keep getting HTTP 429?

Your workspace has exceeded its API request limit.

Refer to **API Limits.md**.

---

## Should I retry HTTP 500?

Yes.

Retry after a short delay.

---

## Should I retry HTTP 400?

No.

Correct the request before retrying.

---

## What is a Correlation ID?

A Correlation ID uniquely identifies an API request.

Provide this value to Support when reporting issues.

---

# Contact Support

General Support

support@ganeshtesting-tenarai.com

Enterprise Support

enterprise@ganeshtesting-tenarai.com

When reporting API errors, include:

- Correlation ID
- Workspace ID
- Timestamp
- HTTP Status Code
- Error Code
- API Endpoint

---

# Related Documentation

- Authentication & Authorization
- API Limits
- Webhooks
- Troubleshooting Guide
- Security & Compliance

---

**Document Version:** 2026.07

© 2026 Ganesh Testing Tenarai Technologies Ltd. All rights reserved.