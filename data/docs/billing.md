# Billing & Subscription Management

**Product:** ganeshtesting_tenarai Enterprise Cloud Platform  
**Version:** v3.2 Enterprise Cloud  
**Documentation Version:** 2026.07  
**Company:** Ganesh Testing tenarai Technologies Ltd.

---

# Overview

The ganeshtesting_tenarai billing platform provides flexible subscription management, usage-based billing, invoicing, payment processing, and enterprise contract management.

Billing is managed at the Workspace level, allowing organizations to maintain separate subscriptions for different business units or environments.

Only users assigned the **Workspace Owner** or **Billing Manager** role may view or modify billing information.

---

# Available Subscription Plans

The platform currently offers four subscription tiers.

| Plan | Intended Usage | Monthly Billing |
|-------|----------------|-----------------|
| Community | Development & Evaluation | Free |
| Professional | Small & Medium Businesses | Monthly or Annual |
| Enterprise | Large Organizations | Annual Contract |
| Enterprise Plus | Mission Critical Workloads | Custom Agreement |

Subscription upgrades take effect immediately.

Downgrades become effective at the beginning of the next billing cycle.

---

# Billing Cycle

Customers may choose one of the following billing frequencies:

- Monthly
- Annual

Enterprise contracts may include custom billing schedules defined in the customer's commercial agreement.

Invoices are generated automatically at the beginning of each billing cycle.

---

# Payment Methods

Supported payment methods include:

- Visa
- Mastercard
- American Express
- Bank Transfer (Enterprise)
- Purchase Order (Enterprise)
- Direct Debit (Selected Regions)

Multiple payment methods may be stored for a single workspace.

---

# Invoice Generation

Invoices are generated automatically after successful billing.

Each invoice includes:

- Invoice Number
- Billing Period
- Workspace Name
- Subscription Plan
- Usage Charges
- Taxes
- Total Amount Due

Invoices can be downloaded in PDF format from:

Administration → Billing → Invoices

Invoices are retained for seven years.

---

# Usage-Based Billing

Certain platform features are billed according to usage.

Examples include:

- API Requests
- Storage Consumption
- Outbound Webhook Deliveries
- Premium Integrations
- Data Export Jobs

Usage is calculated daily and included in the next invoice.

Customers can monitor usage from:

Administration → Billing → Usage

---

# Overage Charges

If your subscription includes usage allowances, exceeding those limits may result in overage charges.

Common overage metrics include:

- API Requests
- Data Storage
- Premium Workflow Executions

Current usage is displayed within the Customer Portal.

---

# Payment Processing

Payments are processed automatically on the invoice due date.

If payment is successful:

- Invoice status becomes **Paid**
- Services remain active
- Receipt is generated

If payment fails:

- Invoice status becomes **Payment Failed**
- Retry attempts begin automatically

---

# Failed Payments

When a payment cannot be processed, the platform attempts automatic retries.

Retry schedule:

| Attempt | Timing |
|----------|--------|
| First Retry | 24 Hours |
| Second Retry | 72 Hours |
| Third Retry | 7 Days |

Customers receive email notifications before each retry.

---

# Account Suspension

If payment remains outstanding after all retry attempts:

- Workspace access may be restricted.
- API requests may be rejected.
- Webhook delivery may pause.
- Scheduled jobs may stop executing.

Data is retained according to the Data Retention Policy.

---

# Subscription Upgrades

Customers may upgrade at any time.

Upgrade benefits become available immediately after successful payment.

Examples:

- Higher API Limits
- Additional Users
- Premium Integrations
- Enterprise Security Features

Prorated charges may apply.

---

# Subscription Downgrades

Downgrades become effective at the next billing cycle.

Features exceeding the limits of the selected plan may become unavailable.

Administrators should review resource usage before downgrading.

---

# Canceling a Subscription

Workspace Owners may request subscription cancellation.

To cancel:

1. Navigate to Administration → Billing.
2. Select Subscription.
3. Choose Cancel Subscription.
4. Confirm cancellation.

Enterprise contracts may require written notice according to contractual terms.

---

# Refund Policy

Refund eligibility depends on the subscription type.

Community Plan:

- No payment required.

Professional Plan:

- Refund requests are evaluated individually.
- Requests must be submitted within 14 days of payment.

Enterprise Plans:

- Refunds are governed by the signed commercial agreement.

Refund approval is not guaranteed.

---

# Taxes

Applicable taxes are calculated according to the customer's billing country.

Examples include:

- VAT
- GST
- Sales Tax

Tax identification numbers may be configured within the Billing Portal.

---

# Currency

Invoices are issued in the currency selected during subscription setup.

Supported currencies include:

- GBP (£)
- USD ($)
- EUR (€)

Currency cannot be changed after invoice generation.

---

# Billing Roles

| Role | Permissions |
|------|-------------|
| Workspace Owner | Full Billing Access |
| Billing Manager | Manage Billing |
| Administrator | View Billing |
| Developer | No Billing Access |
| Read Only | View Limited Information |

---

# Best Practices

Ganesh Testing Technologies recommends:

- Review invoices monthly.
- Enable billing notifications.
- Maintain a backup payment method.
- Monitor usage regularly.
- Upgrade before reaching plan limits.
- Store invoices securely for audit purposes.

---

# Common Billing Issues

## Payment Declined

Possible causes:

- Expired payment card
- Insufficient funds
- Bank authorization failure
- Incorrect billing address

---

## Missing Invoice

Verify:

- Billing cycle
- Invoice filters
- Workspace selection

Invoices remain available for seven years.

---

## Unexpected Charges

Unexpected charges commonly result from:

- Usage-based billing
- Overage charges
- Subscription upgrades
- Additional premium features

Review the Usage Report for detailed breakdowns.

---

## Invoice Shows Incorrect Tax

Verify:

- Billing address
- Tax Identification Number
- Country settings

Contact Billing Support if the issue persists.

---

# Frequently Asked Questions

## Can I change my subscription plan?

Yes.

Workspace Owners may upgrade or downgrade at any time.

---

## Can multiple payment methods be stored?

Yes.

Multiple payment methods are supported.

---

## What happens if my payment fails?

Automatic retry attempts begin according to the billing retry schedule.

---

## Are invoices downloadable?

Yes.

Invoices are available in PDF format from the Billing Portal.

---

## Can I receive invoices by email?

Yes.

Invoice delivery notifications may be enabled in Billing Settings.

---

## How long are invoices retained?

Invoices remain available for seven years.

---

## Can I request a refund?

Professional customers may request refunds within 14 days.

Enterprise refund terms are defined by contract.

---

## Who can manage billing?

Workspace Owners and Billing Managers.

---

# Sensitive Billing Requests

The following requests require manual review by Billing Support:

- Refund requests
- Payment disputes
- Invoice corrections
- Contract amendments
- Purchase Order updates
- Tax exemption requests
- Subscription ownership transfer

Automated systems should escalate these requests to a human support representative.

---

# Contact Billing Support

**Billing Team**

billing@ganeshtesting-tenarai.com

Business Hours:

Monday–Friday

09:00–18:00 UTC

Enterprise customers may contact their Technical Account Manager for urgent billing issues.

---

# Related Documentation

- Getting Started
- Authentication & Authorization
- API Limits
- Security & Compliance
- Frequently Asked Questions

---

**Document Version:** 2026.07

© 2026 Ganesh Testing tenarai Technologies Ltd. All rights reserved.