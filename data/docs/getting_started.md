# Getting Started with ganeshtesting_tenarai

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing Technologies Ltd.

---

# Overview

Welcome to **ganeshtesting_tenarai**, an enterprise-grade cloud platform designed to simplify API integrations, workflow automation, webhook processing, subscription management, and enterprise application connectivity.

The platform enables organizations to securely integrate internal and third-party systems while providing scalable APIs, real-time event processing, audit logging, and enterprise-grade security.

Whether you are integrating your first application or deploying large-scale enterprise workloads, this guide will help you understand the core concepts and quickly begin using the platform.

---

# Intended Audience

This documentation is intended for:

- Software Developers
- Integration Engineers
- DevOps Engineers
- Solution Architects
- System Administrators
- Technical Support Teams
- Enterprise Customers

---

# Platform Features

ganeshtesting_tenarai provides:

- REST APIs
- Webhook Management
- Workflow Automation
- Subscription & Billing
- OAuth 2.0 Authentication
- API Key Management
- Audit Logging
- Role-Based Access Control (RBAC)
- Enterprise Security Controls
- Monitoring & Health APIs
- Third-party Integrations

---

# System Requirements

Supported browsers:

- Google Chrome (Latest)
- Microsoft Edge (Latest)
- Mozilla Firefox ESR
- Safari (Latest)

Supported operating systems:

- Windows 11
- Ubuntu 22.04 LTS
- macOS Sonoma and later

---

# Creating Your Workspace

Every customer account begins with a Workspace.

A Workspace represents an isolated environment where users, API keys, integrations, subscriptions, and audit logs are managed independently.

To create a workspace:

1. Sign in to the Customer Portal.
2. Navigate to **Administration → Workspaces**.
3. Select **Create Workspace**.
4. Enter a unique workspace name.
5. Choose your deployment region.
6. Select your subscription plan.
7. Click **Create**.

Once created, your workspace receives a unique identifier.

Example:

```
Workspace ID:
ws_8F4B19A1
```

---

# Subscription Plans

The platform currently offers the following plans.

| Plan | Intended Usage |
|-------|----------------|
| Community | Development & Evaluation |
| Professional | Small & Medium Businesses |
| Enterprise | Large Organizations |
| Enterprise Plus | Mission Critical Workloads |

Enterprise plans include:

- Higher API limits
- Dedicated Support
- Priority Incident Response
- Custom SLA
- Single Sign-On
- Audit Export
- Dedicated Account Manager

---

# Regions

When creating a workspace you may choose one of the following regions.

- Europe (eu-west-1)
- United Kingdom (uk-south-1)
- United States East (us-east-1)
- Asia Pacific (ap-south-1)

Your data remains within the selected region unless cross-region replication is explicitly enabled.

---

# Accessing the Dashboard

After signing in, the dashboard provides access to:

- Workspace Overview
- API Keys
- Billing
- Integrations
- Webhooks
- Audit Logs
- Users
- Security
- Monitoring
- Notifications

---

# API Base URLs

Production

```
https://api.ganeshtesting-tenarai.com/v1
```

Sandbox

```
https://sandbox-api.ganeshtesting-tenarai.com/v1
```

The Sandbox environment is intended for development and testing only.

Do not connect production applications to the Sandbox environment.

---

# First API Request

Example request

```http
GET /v1/workspaces/me HTTP/1.1
Host: api.ganeshtesting-tenarai.com
Authorization: Bearer eyJhbGciOiJIUzI1Ni...
Accept: application/json
```

Example response

```json
{
  "workspaceId": "ws_8F4B19A1",
  "name": "Production Workspace",
  "plan": "Enterprise",
  "status": "Active",
  "region": "eu-west-1"
}
```

---

# User Roles

The platform supports Role-Based Access Control (RBAC).

Available roles include:

### Workspace Owner

Can perform all administrative actions.

### Administrator

Can manage users, API keys, billing settings, integrations, and security configuration.

### Developer

Can create API keys, configure integrations, and manage webhooks.

### Billing Manager

Can access invoices, payment methods, and subscription settings.

### Read Only

Can view configuration but cannot make changes.

---

# Authentication Overview

ganeshtesting_tenarai supports:

- Bearer Token Authentication
- OAuth 2.0
- Personal Access Tokens
- API Keys
- Single Sign-On (Enterprise)
- Multi-Factor Authentication

Detailed authentication guidance is available in **Authentication.md**.

---

# Best Practices

We recommend the following:

- Use separate workspaces for Development, Staging, and Production.
- Rotate API keys every 90 days.
- Enable Multi-Factor Authentication for administrative users.
- Use OAuth for customer-facing applications.
- Enable Audit Logging.
- Monitor API usage regularly.
- Review security alerts weekly.
- Restrict administrator access to trusted personnel.

---

# Common Mistakes

Avoid the following:

- Using Production API keys in development environments.
- Sharing API keys over email.
- Disabling audit logging.
- Hardcoding credentials in source code.
- Ignoring webhook delivery failures.
- Polling APIs excessively instead of using webhooks.

---

# Environment Recommendations

Recommended workspace strategy:

| Environment | Purpose |
|-------------|----------|
| Development | Local development |
| Testing | QA & Integration Testing |
| Staging | Pre-production validation |
| Production | Live workloads |

Never test experimental integrations directly in Production.

---

# Monitoring

Administrators can monitor:

- API Usage
- Request Volume
- Error Rates
- Webhook Deliveries
- Authentication Failures
- Subscription Usage
- Audit Events

Monitoring dashboards are available from the Customer Portal.

---

# Troubleshooting

## Unable to Sign In

Verify:

- Username
- Password
- Multi-Factor Authentication
- Account Status

---

## Workspace Not Visible

Ensure your account has been assigned to the correct workspace by a Workspace Owner.

---

## API Authentication Failed

Verify:

- Bearer Token
- Token Expiration
- Workspace Permissions

Refer to **Authentication.md** for additional guidance.

---

## Permission Denied

The authenticated user may not have sufficient permissions.

Verify your assigned role.

---

# Frequently Asked Questions

## Can I create multiple workspaces?

Yes.

Enterprise customers may create multiple workspaces depending on their subscription.

---

## Can workspaces be deleted?

Workspace deletion requires Workspace Owner privileges.

Deleted workspaces cannot be recovered after the retention period.

---

## Can I change my deployment region?

Regions cannot be changed after workspace creation.

To migrate to another region, create a new workspace and migrate your integrations.

---

## Is the Sandbox free?

Yes.

Sandbox environments are included with every subscription.

---

## Does Sandbox affect Production?

No.

Sandbox and Production environments are fully isolated.

---

## How do I invite new users?

Navigate to:

Administration → Users → Invite User

---

## Where are API Keys managed?

Administration → API Keys

---

## How do I contact support?

Support information is available at the end of this document.

---

# Contact Support

**General Support**

Email

support@ganeshtesting-tenarai.com

Business Hours

Monday–Friday

09:00–18:00 UTC

---

**Enterprise Support**

enterprise@ganeshtesting-tenarai.com

24×7 Priority Support

Enterprise Plans Only

---

**Billing**

billing@ganeshtesting-tenarai.com

---

**Security**

security@ganeshtesting-tenarai.com

---

**Sales**

sales@ganeshtesting-tenarai.com

---

# Useful Links

Documentation Portal

https://docs.ganeshtesting-tenarai.com

Developer Portal

https://developer.ganeshtesting-tenarai.com

Status Page

https://status.ganeshtesting-tenarai.com

Customer Portal

https://portal.ganeshtesting-tenarai.com

---

# Related Documentation

- Authentication & Authorization
- API Limits
- Billing & Subscription Management
- Integrations
- Webhooks
- Error Codes
- Security & Compliance
- Troubleshooting Guide

---

**Document Version:** 2026.07

© 2026 Ganesh Testing tenarai Technologies Ltd. All rights reserved.