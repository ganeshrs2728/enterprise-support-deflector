# Authentication & Authorization

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing tenarai Technologies Ltd.

---

# Overview

Authentication and authorization are fundamental security mechanisms within the **ganeshtesting_tenarai** platform.

Authentication verifies the identity of a user or application, while authorization determines what resources the authenticated identity is permitted to access.

The platform supports multiple authentication methods to meet the security requirements of organizations ranging from small development teams to large enterprise customers.

---

# Supported Authentication Methods

The platform currently supports:

- Bearer Access Tokens
- Personal Access Tokens (PAT)
- OAuth 2.0 Authorization Code Flow
- API Keys
- Service Accounts
- Single Sign-On (Enterprise)
- Multi-Factor Authentication (MFA)

The recommended authentication method depends on your use case.

| Scenario | Recommended Method |
|----------|--------------------|
| Server-to-Server | API Key |
| Customer Applications | OAuth 2.0 |
| Internal Scripts | Personal Access Token |
| Enterprise Workforce | SAML Single Sign-On |
| Automated Jobs | Service Account |

---

# Authentication Flow

Every incoming API request follows the authentication process below:

1. Client sends a request with authentication credentials.
2. The API validates the credentials.
3. User or application permissions are verified.
4. Workspace access is confirmed.
5. Request proceeds if validation succeeds.
6. An HTTP error is returned if validation fails.

---

# Bearer Token Authentication

Bearer tokens are the recommended authentication mechanism for REST API requests.

Example request:

```http
GET /v1/workspaces/me HTTP/1.1
Host: api.ganeshtesting-tenarai.com
Authorization: Bearer eyJhbGciOiJIUzI1Ni...
Accept: application/json
```

Example successful response:

```json
{
  "workspaceId": "ws_8F4B19A1",
  "name": "Production Workspace",
  "status": "Active"
}
```

---

# OAuth 2.0

Customer-facing applications should use OAuth 2.0 Authorization Code Flow.

Supported grant types:

- Authorization Code
- Client Credentials
- Refresh Token

Unsupported grant types:

- Password Grant
- Implicit Flow

The OAuth authorization endpoint is:

```
https://auth.ganeshtesting-tenarai.com/oauth2/authorize
```

Token endpoint:

```
https://auth.ganeshtesting-tenarai.com/oauth2/token
```

---

# Personal Access Tokens

Personal Access Tokens (PATs) allow authenticated users to access APIs without using OAuth.

PATs should only be used for:

- Local development
- Automation scripts
- Internal tools

PATs should never be embedded into publicly distributed applications.

---

# API Keys

API Keys authenticate server-to-server integrations.

Each API key belongs to a single workspace.

Example:

```
gt_live_xxxxxxxxxxxxxxxxxxxxxxxxx
```

API Keys should:

- Be stored securely
- Never be committed to source control
- Never be embedded inside mobile applications
- Be rotated every 90 days

---

# Service Accounts

Service Accounts enable automated integrations without requiring an individual user account.

Typical use cases include:

- Scheduled jobs
- Data synchronization
- Batch processing
- Monitoring agents

Each Service Account should have only the minimum permissions required.

---

# Multi-Factor Authentication (MFA)

Administrators can enable MFA for all users.

Supported methods include:

- Authenticator Applications (TOTP)
- Security Keys (FIDO2/WebAuthn)

SMS-based MFA is not supported.

Enterprise customers are strongly encouraged to enforce MFA for all administrative accounts.

---

# Single Sign-On (SSO)

Enterprise subscriptions support SAML 2.0 Single Sign-On.

Supported identity providers include:

- Microsoft Entra ID (Azure AD)
- Okta
- Google Workspace
- OneLogin
- Ping Identity

SSO simplifies user provisioning and centralizes authentication management.

---

# Role-Based Access Control (RBAC)

Every authenticated identity is assigned one or more roles.

Available roles include:

| Role | Description |
|------|-------------|
| Workspace Owner | Full administrative access |
| Administrator | User and workspace management |
| Developer | API and integration management |
| Billing Manager | Billing and subscription management |
| Auditor | Read-only access to logs and reports |

Permissions are evaluated for every request.

---

# Token Expiration

Default access token lifetime:

| Token Type | Expiration |
|------------|-----------|
| OAuth Access Token | 60 Minutes |
| Refresh Token | 30 Days |
| Personal Access Token | Until Revoked |
| API Key | Does Not Expire |

Expired tokens cannot be used to access the API.

Applications should automatically request a new access token using a valid refresh token.

---

# Token Rotation

Regular token rotation reduces the risk of credential compromise.

Recommended rotation schedule:

- API Keys: Every 90 days
- Service Account Credentials: Every 90 days
- Personal Access Tokens: Every 90 days

Immediately rotate credentials if compromise is suspected.

---

# Revoking Credentials

Administrators may revoke:

- API Keys
- OAuth Clients
- Personal Access Tokens
- Service Accounts

Revocation takes effect immediately.

Applications using revoked credentials will receive HTTP 401 Unauthorized responses.

---

# Authentication Errors

| HTTP Status | Error Code | Description |
|-------------|------------|-------------|
| 400 | invalid_request | Request is malformed |
| 401 | authentication_failed | Authentication failed |
| 401 | token_expired | Access token expired |
| 401 | invalid_api_key | API key is invalid |
| 403 | insufficient_permissions | User lacks required permissions |
| 403 | workspace_access_denied | User cannot access workspace |

---

# Security Best Practices

Ganesh Testing Technologies recommends the following:

- Enable Multi-Factor Authentication.
- Use OAuth 2.0 for customer-facing applications.
- Rotate API keys every 90 days.
- Store credentials in a secure secrets manager.
- Never expose tokens in browser-side JavaScript.
- Never email API credentials.
- Review audit logs regularly.
- Disable unused credentials immediately.

---

# Common Authentication Issues

## HTTP 401 Unauthorized

Possible causes:

- Expired token
- Invalid API key
- Incorrect Authorization header
- Revoked credentials

---

## HTTP 403 Forbidden

Possible causes:

- Missing permissions
- Incorrect role assignment
- Workspace access restrictions

---

## Invalid Bearer Token

Verify:

- Token has not expired
- Authorization header uses the correct format
- Token belongs to the correct workspace

Correct format:

```
Authorization: Bearer <access_token>
```

---

## OAuth Login Failure

Check:

- Redirect URI
- Client ID
- Client Secret
- User permissions
- Identity Provider configuration

---

# Troubleshooting

### Authentication suddenly stopped working

Possible reasons include:

- Token expiration
- Token revocation
- Password reset
- Workspace suspension
- Identity Provider outage

Review Audit Logs for authentication events.

---

### Service Account Cannot Access API

Verify:

- Service Account is enabled
- Required permissions are assigned
- API key has not been rotated

---

### API Key Compromised

Immediately:

1. Revoke the compromised key.
2. Generate a new key.
3. Update all integrations.
4. Review audit logs.
5. Notify your security team.

---

# Frequently Asked Questions

## Can multiple API keys exist for one workspace?

Yes.

Each workspace can create multiple API keys for different integrations.

---

## Does changing my password invalidate API keys?

No.

API keys remain valid until revoked.

---

## Can API keys expire automatically?

No.

Administrators should rotate them according to organizational security policies.

---

## Should I use OAuth or API Keys?

OAuth is recommended for customer-facing applications.

API Keys are recommended for trusted server-to-server integrations.

---

## Is MFA mandatory?

MFA is optional for Community and Professional plans.

Enterprise administrators can enforce MFA organization-wide.

---

## Can one user belong to multiple workspaces?

Yes.

Users may belong to multiple workspaces depending on permissions.

---

## What happens if my token expires?

The API returns HTTP 401 Unauthorized.

Applications should obtain a new access token using a refresh token.

---

# Contact Support

**General Support**

support@ganeshtesting-tenarai.com

**Enterprise Support**

enterprise@ganeshtesting-tenarai.com

**Security Team**

security@ganeshtesting-tenarai.com

For authentication incidents involving suspected credential compromise, contact the Security Team immediately.

---

# Related Documentation

- Getting Started
- API Limits
- Security & Compliance
- Error Codes
- Troubleshooting Guide

---

**Document Version:** 2026.07

© 2026 Ganesh Testing Tenarai Technologies Ltd. All rights reserved.