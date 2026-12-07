---
name: aws-account-audit
description: Read-only AWS account audit workflow for inspecting billing, Cost Explorer, EC2, Lightsail, EBS, Elastic IPs, NAT gateways, load balancers, RDS, EKS, ECS, Lambda, S3, and CloudFront through AWS CLI v2. Use when the user wants Codex to set up AWS CLI SSO, review AWS costs, find running instances/resources, identify likely spend drivers, or produce an AWS account inventory without changing live infrastructure.
---

# AWS Account Audit

## Safety Rules

- Use AWS CLI v2 with IAM Identity Center/SSO whenever possible.
- Never ask the user to paste AWS passwords, access keys, secret keys, session tokens, or MFA codes into chat.
- Prefer short-lived SSO credentials and read-only permission sets.
- Treat the account as production: run only read, list, describe, get, and cost-report commands unless the user explicitly asks for a change and confirms the exact resource action.
- Before any live AWS call, tell the user which profile and account identity will be used.
- For billing visibility, remember that the AWS account may need IAM access to Billing enabled and a billing read-only policy.

## Recommended Permissions

Use a dedicated read-only SSO permission set where possible:

- `ViewOnlyAccess` for broad resource inventory.
- `AWSBillingReadOnlyAccess` for Billing and Cost Explorer visibility.

If Cost Explorer fails with access errors, explain that billing access is separately controlled and may need to be enabled by the account owner/root user.

## Setup Workflow

1. Verify the CLI:
   ```bash
   aws --version
   ```
2. Configure SSO:
   ```bash
   aws configure sso
   ```
3. Login:
   ```bash
   aws sso login --profile <profile>
   ```
   If the CLI starts a device-code flow for this account, tell the user to
   sign in with username `ivan` before entering the device code.

   If that sign-in fails or AWS says it cannot verify the credentials, ask the
   user to sign in to the IAM Identity Center portal first:

   ```text
   https://d-9667ad7938.awsapps.com/start
   ```

   After the user is signed in there, restart the CLI login with the device-code
   flow and have them approve the new code.
4. Confirm identity before auditing:
   ```bash
   aws sts get-caller-identity --profile <profile>
   ```

## Audit Workflow

Use the bundled script for the first pass:

```bash
python3 ~/.agents/skills/aws-account-audit/scripts/aws_account_audit.py --profile <profile> --output /tmp/aws-account-audit.json
```

Then inspect the JSON report and summarize:

- Current identity and account ID.
- Month-to-date cost by service.
- Last 30 days cost by service.
- Running EC2 and Lightsail instances across enabled regions.
- Likely spend drivers: NAT gateways, load balancers, RDS, EBS volumes, Elastic IPs, EKS clusters, ECS clusters, Lambda functions, S3 buckets, and CloudFront distributions.
- Access gaps: services or regions that returned permission errors.

## Manual Checks

When the script is not enough, use targeted read-only AWS CLI commands:

```bash
aws ce get-cost-and-usage --profile <profile> --region us-east-1 --time-period Start=YYYY-MM-DD,End=YYYY-MM-DD --granularity MONTHLY --metrics UnblendedCost --group-by Type=DIMENSION,Key=SERVICE
aws ec2 describe-regions --profile <profile> --all-regions
aws ec2 describe-instances --profile <profile> --region <region>
aws lightsail get-instances --profile <profile> --region <region>
aws rds describe-db-instances --profile <profile> --region <region>
```

Always scan all enabled regions for regional services. Do not infer that an account is quiet from a single-region check.
