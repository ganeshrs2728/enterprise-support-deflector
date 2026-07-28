# Security & Compliance

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing Tenarai Technologies Ltd.

---

# Overview

Security is a core design principle of the ganeshtesting_tenarai Enterprise Cloud Platform.

The platform is designed to protect customer data, ensure regulatory compliance, and provide secure access to APIs, integrations, and administrative functionality.

This document outlines the security features, operational controls, compliance standards, and recommended security practices for customers using the platform.

---

# Security Principles

ganeshtesting_tenarai is designed around the following principles:

- Least Privilege
- Defence in Depth
- Secure by Default
- Zero Trust
- Encryption Everywhere
- Continuous Monitoring
- Auditability
- Secure Development Lifecycle

---

# Identity & Access Management

The platform supports enterprise-grade identity management through:

- Role-Based Access Control (RBAC)
- Multi-Factor Authentication (MFA)
- OAuth 2.0
- API Keys
- Service Accounts
- SAML 2.0 Single Sign-On

Every authenticated request is evaluated against assigned permissions before access is granted.

---

# Role-Based Access Control (RBAC)

Available roles include:

| Role | Description |
|------|-------------|
| Workspace Owner | Full administrative access |
| Administrator | Manage users and configuration |
| Developer | API and integration management |
| Billing Manager | Billing and subscription access |
| Auditor | Read-only access to audit logs |

Permissions are evaluated for every API request.

---

# Multi-Factor Authentication

MFA is strongly recommended for all administrative users.

Supported methods include:

- Time-based One-Time Password (TOTP)
- FIDO2 Security Keys
- WebAuthn

SMS authentication is not supported.

Enterprise administrators may enforce MFA across the organization.

---

# Single Sign-On (SSO)

Enterprise customers may integrate with:

- Microsoft Entra ID
- Okta
- Google Workspace
- Ping Identity
- OneLogin

Benefits include:

- Centralized identity management
- Automated user provisioning
- Improved security
- Simplified user lifecycle management

---

# Password Policy

User passwords must meet the following requirements:

- Minimum 12 characters
- Uppercase letter
- Lowercase letter
- Number
- Special character

The following are not permitted:

- Dictionary words
- Previously used passwords
- Common password patterns

Passwords are never stored in plain text.

---

# API Key Security

API keys provide server-to-server authentication.

Recommendations:

- Store keys in a secure secrets manager.
- Rotate every 90 days.
- Never commit keys to source control.
- Never expose keys in client-side applications.
- Revoke unused keys immediately.

Compromised API keys should be revoked without delay.

---

# Secrets Management

Store credentials using secure secret management solutions such as:

- HashiCorp Vault
- AWS Secrets Manager
- Azure Key Vault
- Google Secret Manager

Do not store secrets in:

- Source code
- Configuration repositories
- Shared documents
- Chat applications

---

# Encryption

## Encryption in Transit

All network communication uses HTTPS with TLS 1.2 or later.

Older protocols are not supported.

---

## Encryption at Rest

Customer data is encrypted using AES-256.

Encrypted data includes:

- Database records
- Audit logs
- Configuration data
- Stored files
- Backup archives

---

# Data Isolation

Each workspace is logically isolated.

Workspace isolation applies to:

- Users
- API Keys
- Integrations
- Billing
- Audit Logs
- Webhooks

No customer can access another workspace's data.

---

# Audit Logging

Administrative actions are recorded in immutable audit logs.

Examples include:

- User login
- Failed login
- API key creation
- API key rotation
- User invitations
- Role changes
- Billing updates
- Integration changes

Audit logs cannot be modified by end users.

---

# Compliance

The platform is designed to support:

- GDPR
- UK GDPR
- SOC 2 Type II
- ISO/IEC 27001
- ISO/IEC 27017
- ISO/IEC 27018

Customers remain responsible for configuring the platform in accordance with their own regulatory obligations.

---

# Data Retention

The default retention periods are:

| Data Type | Retention |
|-----------|-----------|
| Audit Logs | 365 Days |
| API Logs | 90 Days |
| Webhook Delivery History | 30 Days |
| Invoices | 7 Years |
| Authentication Logs | 180 Days |

Retention policies may vary for Enterprise customers under contractual agreements.

---

# Logging & Monitoring

The platform continuously monitors:

- Authentication attempts
- Failed login activity
- API request volume
- Rate limit violations
- Webhook failures
- Integration errors
- Administrative actions

Suspicious activity may trigger automated alerts.

---

# Security Alerts

Administrators receive notifications for:

- Repeated authentication failures
- Suspicious login attempts
- API key compromise
- Privilege escalation
- Unusual API usage
- New administrator accounts

Alerts are available through:

Administration → Security → Alerts

---

# Incident Response

If a security incident is suspected:

1. Revoke compromised credentials.
2. Disable affected integrations.
3. Review audit logs.
4. Notify internal security teams.
5. Contact Ganesh Testing Technologies Security.

Do not continue using compromised credentials.

---

# Vulnerability Disclosure

Security researchers may report vulnerabilities to:

security@ganeshtesting-tenarai.com

Please include:

- Description
- Steps to reproduce
- Affected endpoint
- Supporting evidence
- Suggested remediation (if available)

Do not publicly disclose vulnerabilities until they have been investigated.

---

# Common Security Issues

## Compromised API Key

Immediately:

- Revoke the key.
- Generate a replacement.
- Update all integrations.
- Review audit logs.
- Notify security administrators.

---

## Suspicious Login

Possible causes:

- Credential compromise
- Shared passwords
- Brute-force attack
- Phishing

Recommended actions:

- Reset password
- Enable MFA
- Review login history
- Revoke active sessions

---

## Unauthorized API Requests

Verify:

- Authorization header
- API key
- Token expiration
- User permissions

---

# Security Best Practices

Ganesh Testing Technologies recommends:

- Enable MFA for all administrators.
- Rotate API keys every 90 days.
- Use SSO where available.
- Apply the principle of least privilege.
- Regularly review audit logs.
- Monitor failed authentication attempts.
- Remove inactive users.
- Store credentials in a secrets manager.
- Use separate workspaces for development and production.
- Keep integrations up to date.

---

# Frequently Asked Questions

## Does the platform encrypt customer data?

Yes.

All customer data is encrypted both in transit and at rest.

---

## Which TLS versions are supported?

TLS 1.2 and TLS 1.3.

Older protocols are not supported.

---

## Does the platform support Single Sign-On?

Yes.

Enterprise subscriptions support SAML 2.0.

---

## Are passwords stored securely?

Yes.

Passwords are hashed using modern industry-standard password hashing algorithms.

---

## How often should API keys be rotated?

Every 90 days, or immediately if compromise is suspected.

---

## Where should API keys be stored?

Store API keys in a secure secrets manager.

Never embed credentials in application source code.

---

## How do I report a security vulnerability?

Email:

security@ganeshtesting-tenarai.com

---

## What should I do if my credentials are compromised?

Immediately:

1. Revoke the affected credentials.
2. Generate replacements.
3. Review audit logs.
4. Notify your security team.
5. Contact Ganesh Testing Technologies Security.

---

# Contact Security Team

Security Operations Centre (SOC)

security@ganeshtesting-tenarai.com

Critical security incidents are monitored 24×7 for Enterprise customers.

For urgent incidents, include:

- Workspace ID
- Correlation ID
- Incident Time (UTC)
- Description
- Impact Assessment

---

# Related Documentation

- Authentication & Authorization
- API Limits
- Webhooks
- Error Codes
- Troubleshooting Guide

---

**Document Version:** 2026.07

© 2026 Ganesh Testing Tenarai Technologies Ltd. All rights reserved.