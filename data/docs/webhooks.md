# Webhooks

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing tenarai Technologies Ltd.

---

# Overview

Webhooks enable ganeshtesting_tenarai to deliver real-time event notifications to external systems whenever specific actions occur within the platform.

Instead of polling the REST API for updates, applications can subscribe to webhook events and receive HTTP POST requests whenever an event is triggered.

Webhooks provide lower latency, reduce unnecessary API traffic, and simplify event-driven integrations.

---

# How Webhooks Work

Webhook delivery follows the lifecycle below:

1. A business event occurs.
2. The platform creates an event payload.
3. The payload is digitally signed.
4. An HTTPS POST request is sent to the configured endpoint.
5. Your application validates the signature.
6. Your application processes the event.
7. A successful HTTP response acknowledges delivery.

---

# Supported Event Types

The platform currently publishes the following event categories.

## Workspace Events

- workspace.created
- workspace.updated
- workspace.deleted

## User Events

- user.created
- user.updated
- user.deleted

## Authentication Events

- api_key.created
- api_key.rotated
- api_key.revoked

## Billing Events

- invoice.created
- invoice.paid
- invoice.payment_failed
- subscription.created
- subscription.updated
- subscription.cancelled

## Integration Events

- integration.created
- integration.updated
- integration.failed

## Security Events

- login.failed
- login.suspicious
- credential.revoked

Additional event types may be introduced in future platform releases.

---

# Creating a Webhook Endpoint

To configure a webhook:

1. Navigate to **Administration → Webhooks**.
2. Select **Create Endpoint**.
3. Enter a valid HTTPS URL.
4. Select the event types.
5. Generate a signing secret.
6. Save the configuration.
7. Perform a test delivery.

---

# Endpoint Requirements

Webhook endpoints must:

- Use HTTPS.
- Accept HTTP POST requests.
- Respond within 10 seconds.
- Return a valid HTTP status code.
- Validate webhook signatures.

The platform does not support HTTP endpoints.

---

# Example Webhook Request

```http
POST /webhooks HTTP/1.1
Host: customer.example.com
Content-Type: application/json
X-GTT-Event: invoice.paid
X-GTT-Signature: sha256=6f34c8...

{
  "eventId": "evt_3AB91",
  "eventType": "invoice.paid",
  "workspaceId": "ws_1001",
  "timestamp": "2026-07-28T09:30:00Z",
  "data": {
    "invoiceId": "INV-10492",
    "amount": 249.99,
    "currency": "GBP"
  }
}
```

---

# Signature Verification

Every webhook request contains a cryptographic signature.

Header:

```
X-GTT-Signature
```

Applications must verify this signature before processing the payload.

Failure to validate signatures may allow malicious requests to be accepted.

---

# Signing Algorithm

Webhook payloads are signed using:

```
HMAC SHA256
```

The signing secret is generated when the webhook endpoint is created.

Never expose the signing secret publicly.

---

# Signature Validation Failure

If signature validation fails:

- Reject the request.
- Return HTTP 401 Unauthorized.
- Log the incident.
- Do not process the payload.

---

# Delivery Timeout

Webhook requests must complete within:

```
10 seconds
```

Long-running processing should be delegated to asynchronous workers.

---

# Retry Policy

If delivery fails, ganeshtesting_tenarai automatically retries the event.

Retry schedule:

| Attempt | Delay |
|---------|-------|
| First Retry | 1 minute |
| Second Retry | 5 minutes |
| Third Retry | 15 minutes |
| Fourth Retry | 1 hour |
| Fifth Retry | 6 hours |

Retries continue for up to 24 hours.

---

# Successful Delivery

The platform considers delivery successful when the endpoint returns:

- HTTP 200 OK
- HTTP 201 Created
- HTTP 202 Accepted
- HTTP 204 No Content

No further retries are attempted.

---

# Failed Delivery

Retries occur when the endpoint returns:

- HTTP 500
- HTTP 502
- HTTP 503
- HTTP 504
- Connection Timeout
- Network Failure

---

# Idempotency

Webhook consumers must treat every event as idempotent.

The same event may be delivered multiple times.

Applications should use:

```
eventId
```

to detect duplicates.

Duplicate deliveries should not create duplicate business operations.

---

# Event Ordering

Webhook delivery order is not guaranteed.

Applications must not assume:

- invoice.created always arrives before invoice.paid
- user.created always arrives before user.updated

Business logic should tolerate out-of-order events.

---

# Duplicate Events

Duplicate delivery may occur because of:

- Network failures
- Retry attempts
- Endpoint timeouts

Applications should safely ignore duplicate event IDs.

---

# Dead Letter Queue (DLQ)

Events that cannot be delivered after all retry attempts are placed into the Dead Letter Queue.

Administrators can:

- Review failed deliveries
- Retry manually
- Download event payloads
- View delivery history

---

# Payload Size

Maximum webhook payload size:

```
1 MB
```

Larger events are rejected.

---

# Security Recommendations

Ganesh Testing Technologies recommends:

- Always validate signatures.
- Store signing secrets securely.
- Rotate signing secrets every 90 days.
- Reject unsigned requests.
- Use HTTPS only.
- Log delivery failures.
- Process webhooks asynchronously.
- Never expose secrets in logs.

---

# Best Practices

Recommended webhook architecture:

- Receive request
- Validate signature
- Return HTTP 200 immediately
- Queue background processing
- Process asynchronously
- Retry failed internal operations

Avoid performing long-running business logic before acknowledging receipt.

---

# Common Delivery Problems

## HTTP 401 Unauthorized

Possible causes:

- Invalid signature
- Incorrect signing secret
- Missing signature header

---

## HTTP 404 Not Found

Verify:

- Endpoint URL
- Reverse proxy configuration
- Routing rules

---

## HTTP 500 Internal Server Error

Possible causes:

- Application exception
- Database unavailable
- Downstream service failure

---

## Connection Timeout

Possible causes:

- Slow application
- Firewall
- DNS issues
- Network outage

---

## Duplicate Events

This behaviour is expected.

Applications should process events using idempotent logic.

---

# Monitoring Webhook Deliveries

Administrators can review:

- Delivery Status
- Retry Count
- Response Time
- HTTP Status
- Last Delivery Time
- Failure Reason

Location:

Administration → Webhooks → Delivery History

---

# Frequently Asked Questions

## Are webhooks guaranteed to be delivered?

The platform retries failed deliveries for up to 24 hours.

However, permanent delivery cannot be guaranteed if the destination remains unavailable.

---

## Can I configure multiple webhook endpoints?

Yes.

Each workspace may configure multiple endpoints.

---

## Do webhook retries consume API quota?

No.

Webhook delivery operates independently from REST API limits.

---

## How do I rotate the signing secret?

Navigate to:

Administration → Webhooks

Select the endpoint and choose:

Rotate Signing Secret

---

## Why am I receiving duplicate events?

Duplicate delivery is expected during retry scenarios.

Applications should use the eventId field to ensure idempotent processing.

---

## Can webhook payloads be replayed?

Administrators may manually replay failed events from the Delivery History page.

---

## What happens if my endpoint is unavailable?

The platform retries delivery automatically for up to 24 hours before moving the event to the Dead Letter Queue.

---

# Contact Support

General Support

support@ganeshtesting-tenarai.com

Enterprise Support

enterprise@ganeshtesting-tenarai.com

Security Team

security@ganeshtesting-tenarai.com

When reporting webhook issues, include:

- Workspace ID
- Endpoint URL
- Event ID
- Timestamp
- HTTP Response Code

---

# Related Documentation

- Authentication & Authorization
- API Limits
- Integrations
- Error Codes
- Troubleshooting Guide
- Security & Compliance

---

**Document Version:** 2026.07

© 2026 Ganesh Testing tenarai Technologies Ltd. All rights reserved.