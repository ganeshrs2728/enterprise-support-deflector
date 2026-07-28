# API Limits & Usage Policies

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing Technologies Ltd.

---

# Overview

The ganeshtesting_tenarai platform enforces API rate limits to ensure fair resource allocation, maintain platform stability, and provide consistent performance for all customers.

Rate limits prevent excessive API usage from negatively impacting other workspaces and help protect platform availability.

Every API request is evaluated against the configured rate limits for the authenticated workspace.

---

# Why Rate Limits Exist

Rate limiting protects the platform by:

- Preventing abuse
- Protecting backend services
- Ensuring fair usage
- Reducing accidental request storms
- Maintaining service reliability

Customers should design applications that gracefully handle temporary rate limiting.

---

# Default API Limits

Unless otherwise specified in your subscription agreement, the following limits apply.

| Plan | Requests / Minute | Daily Requests |
|------|-------------------:|---------------:|
| Community | 100 | 25,000 |
| Professional | 500 | 250,000 |
| Enterprise | 2,000 | Unlimited* |
| Enterprise Plus | Custom | Custom |

*Enterprise plans are subject to fair usage policies.

---

# Rate Limit Window

Rate limits are calculated using a rolling one-minute window.

The rolling window continuously evaluates request volume rather than resetting at fixed time intervals.

This approach provides smoother traffic management while reducing sudden spikes.

---

# HTTP 429 Too Many Requests

When the configured request threshold is exceeded, the platform returns:

HTTP Status

```
429 Too Many Requests
```

Error Code

```
rate_limit_exceeded
```

Example response

```json
{
  "error": {
    "code": "rate_limit_exceeded",
    "message": "The API request rate limit has been exceeded.",
    "retryAfter": 30
  }
}
```

Applications should pause requests and retry after the recommended delay.

---

# Retry-After Header

When available, the API includes the following response header:

```
Retry-After: 30
```

The value represents the number of seconds the client should wait before attempting another request.

Clients should always respect this header.

---

# Burst Traffic

Short traffic bursts above the sustained rate limit may succeed.

However:

- Burst capacity is not guaranteed.
- Burst limits may vary by region.
- Applications should never rely on burst capacity for normal workloads.

---

# Recommended Retry Strategy

Applications should implement exponential backoff.

Recommended configuration:

| Attempt | Delay |
|---------|------:|
| First Retry | 2 seconds |
| Second Retry | 4 seconds |
| Third Retry | 8 seconds |

Retry no more than three times.

Introduce random jitter to reduce synchronized retries.

---

# Daily Usage Quotas

Community and Professional subscriptions include daily request quotas.

When the daily quota is exhausted, additional requests will be rejected until the quota resets.

Enterprise subscriptions are governed by contractual usage limits.

---

# Background Jobs

Background processing jobs use a separate execution queue.

These operations:

- Do not consume REST API request limits
- Are subject to internal processing quotas
- May experience delays during platform maintenance

---

# Bulk Operations

Bulk import and export endpoints use independent limits.

Examples include:

- User imports
- Contact imports
- Data synchronization
- Scheduled exports

Bulk operations should be scheduled during off-peak hours whenever possible.

---

# Webhook Delivery Limits

Webhook delivery is independent from REST API rate limiting.

Webhook retries:

- Do not consume API quota.
- Are automatically managed by the platform.
- Continue for up to 24 hours.
- Use exponential retry intervals.

For webhook configuration details, refer to **Webhooks.md**.

---

# Monitoring API Usage

Administrators can monitor usage through:

Administration → Monitoring → API Usage

Available metrics include:

- Requests per minute
- Daily request count
- Error rate
- HTTP 429 responses
- Average latency
- Top API consumers

Usage reports are retained for 90 days.

---

# Enterprise Custom Limits

Enterprise customers may request:

- Higher sustained throughput
- Larger burst capacity
- Dedicated API gateways
- Regional traffic isolation
- Private connectivity

Requests are reviewed by the Enterprise Support team.

---

# Best Practices

Ganesh Testing Technologies recommends:

- Cache frequently requested data.
- Avoid polling every few seconds.
- Use webhooks whenever available.
- Batch requests where supported.
- Respect Retry-After headers.
- Implement exponential backoff.
- Monitor API consumption weekly.
- Test integrations using Sandbox before Production deployment.

---

# Common Mistakes

Avoid:

- Infinite retry loops.
- Ignoring HTTP 429 responses.
- Polling instead of webhooks.
- Sharing one API key across multiple applications.
- Running load tests against Production without approval.

---

# Troubleshooting

## Receiving Frequent HTTP 429 Responses

Possible causes:

- Excessive polling
- Parallel requests
- Multiple applications sharing one API key
- Poor retry implementation
- Bulk imports during peak hours

---

## Unexpected Traffic Spikes

Review:

- Background jobs
- Scheduled integrations
- Third-party connectors
- Monitoring dashboards

---

## Retry Strategy Not Working

Verify:

- Exponential backoff is enabled.
- Retry count does not exceed three attempts.
- Retry-After header is honoured.

---

## Daily Quota Reached

Options include:

- Wait for quota reset.
- Upgrade your subscription.
- Contact Enterprise Support for higher limits.

---

# Frequently Asked Questions

## Does webhook traffic count toward API limits?

No.

Webhook delivery is managed independently.

---

## Can I request higher API limits?

Yes.

Enterprise customers may request custom limits by contacting Enterprise Support.

---

## Does Sandbox have rate limits?

Yes.

Sandbox environments use lower limits than Production to protect shared infrastructure.

---

## Are rate limits applied per user?

No.

Rate limits are applied per workspace.

---

## How can I monitor my current usage?

Navigate to:

Administration → Monitoring → API Usage

---

## What happens if I ignore HTTP 429?

Continued requests may be rejected until your request rate falls below the configured threshold.

---

## Can background jobs trigger HTTP 429?

No.

Background jobs use separate processing queues.

---

# Contact Support

**General Support**

support@ganeshtesting-tenarai.com

**Enterprise Support**

enterprise@ganeshtesting-tenarai.com

If you require higher API limits or experience persistent rate limiting, contact Enterprise Support with your Workspace ID and expected traffic profile.

---

# Related Documentation

- Getting Started
- Authentication & Authorization
- Webhooks
- Error Codes
- Troubleshooting Guide

---

**Document Version:** 2026.07

© 2026 Ganesh Testing tenarai Technologies Ltd. All rights reserved.