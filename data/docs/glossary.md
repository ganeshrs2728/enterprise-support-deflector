# Glossary

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing tenarai Technologies Ltd.

---

# Overview

This glossary defines common technical terms, platform concepts, and enterprise terminology used throughout the ganeshtesting_tenarai documentation.

These definitions are intended to provide a consistent understanding of the platform and its architecture.

---

# A

## API

Application Programming Interface.

A set of HTTP endpoints that allows applications to interact programmatically with the ganeshtesting_tenarai platform.

---

## API Gateway

The public entry point for all REST API requests.

The API Gateway performs authentication, authorization, request validation, routing, rate limiting, and logging before forwarding requests to backend services.

---

## API Key

A long-lived credential used to authenticate trusted server-to-server integrations.

API Keys should be stored securely and rotated regularly.

---

## Audit Log

An immutable record of security-sensitive or administrative actions performed within a workspace.

Audit logs include events such as:

- User login
- API key creation
- Role assignment
- Billing changes
- Integration updates

---

# B

## Bearer Token

An OAuth access token supplied in the Authorization header.

Example

```
Authorization: Bearer eyJhbGciOi...
```

Bearer tokens provide temporary authenticated access to the REST API.

---

## Billing Manager

A predefined workspace role responsible for managing invoices, subscriptions, payment methods, and billing settings.

---

## Burst Limit

A temporary allowance permitting short periods of API traffic above the normal sustained request limit.

Burst capacity should never be relied upon for normal workloads.

---

# C

## Correlation ID

A unique identifier assigned to every request processed by the platform.

Correlation IDs allow Support engineers to locate request logs quickly.

Example

```
corr_82A91EF4
```

---

## Customer Portal

The web application used to manage:

- Workspaces
- Users
- Billing
- API Keys
- Integrations
- Monitoring

---

# D

## Dead Letter Queue (DLQ)

A queue used to store webhook events that cannot be successfully delivered after all retry attempts.

Administrators may replay failed events from the Delivery History page.

---

## Developer Portal

A website containing API documentation, SDK downloads, release notes, and integration guides.

URL

```
https://developer.ganeshtesting-tenarai.com
```

---

# E

## Enterprise Plan

The highest commercial subscription tier offering:

- Priority Support
- SAML Single Sign-On
- Higher API limits
- Dedicated Account Manager
- Custom SLAs

---

## Event

A record describing a business action that has occurred within the platform.

Examples include:

- invoice.paid
- user.created
- integration.failed

---

# H

## HMAC SHA256

A cryptographic algorithm used to verify webhook signatures.

Applications should validate every webhook request using the configured signing secret.

---

## HTTP 429

The HTTP status returned when API request limits have been exceeded.

Applications should implement exponential backoff before retrying.

---

# I

## Idempotency

The property of performing the same operation multiple times without changing the final result.

Webhook consumers should process events idempotently to prevent duplicate business operations.

---

## Integration

A configured connection between ganeshtesting_tenarai and an external system.

Examples include:

- Salesforce
- Slack
- Microsoft Teams
- Jira

---

# J

## JSON

JavaScript Object Notation.

The standard data format used by the REST API.

---

# M

## Multi-Factor Authentication (MFA)

An authentication mechanism requiring multiple independent verification factors.

Supported methods include:

- Authenticator Applications
- FIDO2 Security Keys

---

# O

## OAuth 2.0

An industry-standard authorization framework allowing users to grant limited access to applications without sharing passwords.

Recommended for customer-facing integrations.

---

# P

## Personal Access Token (PAT)

A user-generated credential intended for development, automation, and command-line tools.

PATs should never be embedded into publicly distributed software.

---

## Production Environment

The live environment used to process customer workloads.

Production environments should not be used for testing experimental integrations.

---

# R

## Rate Limit

The maximum number of API requests allowed during a defined time window.

Rate limits help maintain platform stability and fair usage.

---

## RBAC

Role-Based Access Control.

A security model where permissions are assigned according to predefined user roles.

---

## REST API

The HTTP interface used by applications to communicate with ganeshtesting_tenarai.

The REST API supports standard HTTP methods:

- GET
- POST
- PUT
- PATCH
- DELETE

---

# S

## Sandbox

A non-production environment used for development and testing.

Sandbox environments are isolated from Production.

---

## Service Account

A non-human account used by automated systems and scheduled jobs.

Service Accounts should be granted only the minimum required permissions.

---

## Single Sign-On (SSO)

An authentication mechanism allowing users to access multiple applications using a single identity provider.

Supported through SAML 2.0.

---

## Signing Secret

A secret value used to validate webhook signatures.

Signing secrets must never be disclosed publicly.

---

## SLA

Service Level Agreement.

A contractual commitment defining expected service availability, response times, and support obligations.

---

## Status Page

The public website providing real-time information about platform availability and incidents.

URL

```
https://status.ganeshtesting-tenarai.com
```

---

# T

## Technical Account Manager (TAM)

A dedicated customer success engineer assigned to Enterprise customers.

The TAM assists with onboarding, architecture reviews, upgrades, and operational guidance.

---

## TLS

Transport Layer Security.

The protocol used to encrypt communications between clients and the platform.

TLS 1.2 and TLS 1.3 are supported.

---

# W

## Webhook

A mechanism for delivering real-time event notifications using HTTP POST requests.

Webhooks eliminate the need for continuous API polling.

---

## Webhook Signing Secret

A unique secret generated for every webhook endpoint.

Applications use the signing secret together with HMAC SHA256 to verify incoming webhook requests.

---

## Workspace

The primary logical container within ganeshtesting_tenarai.

Every workspace contains its own:

- Users
- API Keys
- Billing
- Integrations
- Audit Logs
- Security Policies

Data is isolated between workspaces.

---

## Workspace Owner

The highest administrative role within a workspace.

Workspace Owners can:

- Manage users
- Configure billing
- Rotate API keys
- Manage integrations
- Delete workspaces

---

# Frequently Asked Questions

## What is the difference between an API Key and a Bearer Token?

API Keys are long-lived credentials used primarily for server-to-server integrations.

Bearer Tokens are short-lived OAuth access tokens intended for authenticated user sessions.

---

## What is a Workspace?

A Workspace is an isolated environment containing users, billing information, integrations, API keys, and security configuration.

---

## Why are Correlation IDs important?

Correlation IDs allow Support engineers to locate request logs quickly during incident investigations.

---

## What is idempotency?

Idempotency ensures that processing the same request or webhook event multiple times produces the same final outcome.

---

# Related Documentation

- Getting Started
- Authentication & Authorization
- API Limits
- Webhooks
- Security & Compliance
- Troubleshooting Guide

---

**Document Version:** 2026.07

© 2026 Ganesh Testing tenarai Technologies Ltd. All rights reserved.