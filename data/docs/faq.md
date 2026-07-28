# Frequently Asked Questions (FAQ)

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing Tenarai Technologies Ltd.

---

# Overview

This document answers the most frequently asked questions about the ganeshtesting_tenarai Enterprise Cloud Platform.

Questions cover account management, authentication, API usage, billing, integrations, webhooks, security, and troubleshooting.

If your question is not answered here, contact the Support Team.

---

# Account & Workspace

## How do I create a workspace?

After signing in, navigate to **Administration → Workspaces → Create Workspace** and follow the setup wizard.

---

## Can I have multiple workspaces?

Yes.

Professional and Enterprise customers can create multiple workspaces depending on their subscription.

---

## Can I rename a workspace?

Yes.

Workspace Owners may rename a workspace from Workspace Settings.

---

## Can I delete a workspace?

Yes.

Only Workspace Owners can delete a workspace.

Deleted workspaces cannot be recovered after the retention period.

---

## Can one user belong to multiple workspaces?

Yes.

A user can be assigned different roles across multiple workspaces.

---

# Authentication

## Which authentication method should I use?

Recommended methods:

- OAuth 2.0 for customer-facing applications.
- API Keys for server-to-server integrations.
- Personal Access Tokens for development.
- SAML Single Sign-On for Enterprise customers.

---

## Why am I receiving HTTP 401?

Possible causes include:

- Expired token
- Invalid API key
- Incorrect Authorization header
- Revoked credentials

---

## Does the platform support Multi-Factor Authentication?

Yes.

Authenticator applications and FIDO2 security keys are supported.

---

## How often should API keys be rotated?

Ganesh Testing Technologies recommends rotating API keys every 90 days or immediately if compromise is suspected.

---

# API Usage

## Why am I receiving HTTP 429?

Your workspace has exceeded its configured API request limit.

Implement exponential backoff and respect the Retry-After response header.

---

## Does Sandbox have different API limits?

Yes.

Sandbox environments have lower rate limits than Production.

---

## Can Enterprise customers request higher API limits?

Yes.

Enterprise Support can configure custom limits based on your workload.

---

## Are API limits applied per user?

No.

Limits are applied per workspace.

---

## Should I poll the API continuously?

No.

Use webhooks whenever possible instead of continuous polling.

---

# Billing

## How do I upgrade my subscription?

Navigate to:

Administration → Billing → Subscription

Select the desired plan and confirm the upgrade.

---

## When do upgrades become active?

Immediately after successful payment.

---

## When do downgrades become effective?

At the beginning of the next billing cycle.

---

## Can I change my billing frequency?

Professional customers can switch between monthly and annual billing.

Enterprise billing schedules are defined by contract.

---

## Where can I download invoices?

Administration → Billing → Invoices

Invoices are available in PDF format.

---

## How long are invoices retained?

Invoices remain available for seven years.

---

## What happens if my payment fails?

The platform retries payment automatically according to the billing retry schedule.

If payment continues to fail, services may be restricted.

---

## Can I request a refund?

Professional customers may request refunds within 14 days of payment.

Enterprise refund requests are governed by contractual agreements.

Refund requests require manual review by Billing Support.

---

## Why is my invoice higher this month?

Possible reasons include:

- Usage-based billing
- Overage charges
- Subscription upgrade
- Additional premium features

---

# Integrations

## Which integrations are supported?

Supported integrations include:

- Slack
- Microsoft Teams
- Salesforce
- HubSpot
- Jira
- ServiceNow
- Zapier
- GitHub

---

## Can I connect multiple Slack workspaces?

Yes.

Each workspace can configure multiple Slack integrations.

---

## Does Salesforce require OAuth?

Yes.

Salesforce integrations require OAuth 2.0 authentication.

---

## What happens if an integration token expires?

The integration status changes to **Authentication Required** until credentials are refreshed.

---

# Webhooks

## Why am I receiving duplicate webhook events?

Duplicate deliveries are expected during retry scenarios.

Applications should process webhook events using idempotent logic.

---

## Do webhook retries consume API limits?

No.

Webhook delivery operates independently from REST API rate limits.

---

## How long are failed webhooks retried?

Webhook deliveries are retried automatically for up to 24 hours.

---

## How do I verify webhook authenticity?

Validate the `X-GTT-Signature` header using the webhook signing secret and HMAC SHA256.

---

## Can I replay failed webhook events?

Yes.

Administrators can replay failed deliveries from the Delivery History page.

---

# Error Handling

## Should I retry HTTP 400?

No.

Correct the request before retrying.

---

## Should I retry HTTP 500?

Yes.

Retry after a short delay.

---

## What is a Correlation ID?

A Correlation ID uniquely identifies a request.

Include it when contacting Support.

---

## Why am I receiving HTTP 403?

Your authenticated account lacks the required permissions.

---

# Security

## Does the platform support SAML Single Sign-On?

Yes.

Enterprise plans support SAML 2.0.

---

## Are passwords stored securely?

Passwords are stored using industry-standard hashing algorithms.

---

## How should API keys be stored?

Store API keys in a secure secrets manager.

Never commit credentials to source control.

---

## What should I do if my API key is compromised?

Immediately:

- Revoke the API key.
- Generate a replacement.
- Update all integrations.
- Review audit logs.

---

## Does the platform support audit logs?

Yes.

Audit logs are available for administrative activities and authentication events.

---

# Performance

## My API requests are slow.

Possible causes:

- Large payloads
- High traffic
- Network latency
- Third-party dependency delays

Monitor API latency from the Customer Portal.

---

## How can I improve API performance?

Recommended practices:

- Enable caching.
- Batch requests.
- Use pagination.
- Reduce polling.
- Prefer webhooks.

---

# Administration

## Who can manage users?

Workspace Owners and Administrators.

---

## Who can manage billing?

Workspace Owners and Billing Managers.

---

## Can I disable an integration temporarily?

Yes.

Integrations can be disabled without deleting the configuration.

---

## Can I rotate webhook signing secrets?

Yes.

Navigate to:

Administration → Webhooks → Rotate Signing Secret

---

# Support

## How do I contact Support?

General Support

support@ganeshtesting-tenarai.com

Business Hours

Monday–Friday

09:00–18:00 UTC

---

## How do Enterprise customers receive support?

Enterprise customers receive:

- 24×7 Priority Support
- Dedicated Technical Account Manager
- Priority Incident Response

---

## What information should I provide when opening a support ticket?

Include:

- Workspace ID
- Correlation ID
- Timestamp
- API Endpoint
- Error Code
- HTTP Status
- Steps to reproduce

---

# Related Documentation

- Getting Started
- Authentication & Authorization
- API Limits
- Billing & Subscription Management
- Integrations
- Webhooks
- Error Codes
- Troubleshooting Guide
- Security & Compliance

---

**Document Version:** 2026.07

© 2026 Ganesh Testing Tenarai Technologies Ltd. All rights reserved.