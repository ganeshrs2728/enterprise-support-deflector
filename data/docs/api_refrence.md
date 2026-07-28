# REST API Reference

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**API Version:** v1

---

# Overview

The ganeshtesting_tenarai REST API enables secure programmatic access to platform resources including workspaces, users, API keys, integrations, webhooks, billing, and monitoring.

The API follows REST principles and uses JSON for all request and response payloads.

---

# Base URLs

Production

```
https://api.ganeshtesting-tenarai.com/v1
```

Sandbox

```
https://sandbox-api.ganeshtesting-tenarai.com/v1
```

---

# Authentication

Every request must include a valid Bearer Token.

Example

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5...
```

Requests without authentication return:

```
401 Unauthorized
```

---

# HTTP Headers

Required

| Header | Description |
|---------|-------------|
| Authorization | Bearer Access Token |
| Accept | application/json |

Optional

| Header | Description |
|---------|-------------|
| Content-Type | application/json |
| X-Correlation-ID | Client supplied request identifier |

---

# Workspace APIs

## List Workspaces

### Endpoint

```http
GET /v1/workspaces
```

### Description

Returns all workspaces visible to the authenticated user.

### Response

```json
{
  "data": [
    {
      "workspaceId": "ws_1001",
      "name": "Production",
      "plan": "Enterprise",
      "status": "Active"
    }
  ]
}
```

### Possible Responses

- 200 OK
- 401 Unauthorized
- 403 Forbidden

---

## Get Workspace

```http
GET /v1/workspaces/{workspaceId}
```

Returns details for a specific workspace.

---

## Create Workspace

```http
POST /v1/workspaces
```

### Request

```json
{
  "name": "Finance Production",
  "region": "eu-west-1",
  "plan": "Enterprise"
}
```

### Response

```json
{
  "workspaceId": "ws_48329",
  "status": "Provisioning"
}
```

---

# API Key APIs

## List API Keys

```http
GET /v1/api-keys
```

Returns all API keys for the current workspace.

---

## Create API Key

```http
POST /v1/api-keys
```

### Request

```json
{
  "name": "Production Integration"
}
```

### Response

```json
{
  "apiKey": "gt_live_xxxxxxxxxxxxxxxxxxxxx"
}
```

---

## Rotate API Key

```http
POST /v1/api-keys/{keyId}/rotate
```

Rotates an existing API key.

The previous key becomes invalid immediately after rotation.

---

## Revoke API Key

```http
DELETE /v1/api-keys/{keyId}
```

Revokes the specified API key.

---

# User APIs

## List Users

```http
GET /v1/users
```

Returns all users within the current workspace.

---

## Invite User

```http
POST /v1/users
```

### Request

```json
{
  "email": "john.smith@example.com",
  "role": "Developer"
}
```

---

## Update User

```http
PATCH /v1/users/{userId}
```

Updates user role or profile information.

---

## Remove User

```http
DELETE /v1/users/{userId}
```

Deletes a user from the workspace.

---

# Integration APIs

## List Integrations

```http
GET /v1/integrations
```

Returns configured integrations.

---

## Create Integration

```http
POST /v1/integrations
```

Creates a new integration.

---

## Disable Integration

```http
POST /v1/integrations/{integrationId}/disable
```

Temporarily disables an integration.

---

# Webhook APIs

## List Webhooks

```http
GET /v1/webhooks
```

---

## Create Webhook

```http
POST /v1/webhooks
```

### Request

```json
{
  "url": "https://example.com/webhooks",
  "events": [
    "invoice.paid",
    "user.created"
  ]
}
```

---

## Replay Failed Delivery

```http
POST /v1/webhooks/{eventId}/replay
```

Replays a previously failed webhook delivery.

---

# Billing APIs

## Retrieve Current Subscription

```http
GET /v1/billing/subscription
```

---

## List Invoices

```http
GET /v1/billing/invoices
```

---

## Download Invoice

```http
GET /v1/billing/invoices/{invoiceId}
```

Returns a PDF invoice.

---

# Monitoring APIs

## Usage Statistics

```http
GET /v1/monitoring/usage
```

Returns:

- API Requests
- Error Rate
- Average Latency
- Webhook Deliveries

---

## Health Check

```http
GET /v1/health
```

### Response

```json
{
  "status": "Healthy",
  "version": "3.2.0"
}
```

---

# Pagination

Endpoints supporting pagination return:

```json
{
  "page": 1,
  "pageSize": 50,
  "totalRecords": 215,
  "hasNextPage": true,
  "data": []
}
```

---

# Rate Limits

Default API limits

Community

100 requests/minute

Professional

500 requests/minute

Enterprise

2,000 requests/minute

Refer to **API Limits.md** for complete details.

---

# Common Error Responses

| Status | Error Code | Description |
|---------|------------|-------------|
| 400 | invalid_request | Invalid request payload |
| 401 | authentication_failed | Invalid credentials |
| 403 | insufficient_permissions | Permission denied |
| 404 | resource_not_found | Resource unavailable |
| 409 | resource_conflict | Duplicate resource |
| 429 | rate_limit_exceeded | Too many requests |
| 500 | internal_server_error | Platform error |

---

# Best Practices

- Use HTTPS for all requests.
- Implement exponential backoff for transient failures.
- Rotate API keys regularly.
- Respect the Retry-After header.
- Validate webhook signatures.
- Log Correlation IDs.
- Avoid hardcoding credentials.

---

# Related Documentation

- Authentication & Authorization
- API Limits
- Webhooks
- Error Codes
- Troubleshooting Guide

---

**Document Version:** 2026.07

© 2026 Ganesh Testing Tenarai Technologies Ltd.