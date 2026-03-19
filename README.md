# AWS Org Breakdown

Recursively walks your AWS Organizations hierarchy and prints a tree of OUs and accounts with IDs and account status.

## Prerequisites

- AWS CloudShell (Python 3 and boto3 are pre-installed)
- IAM permissions:
  - `organizations:ListRoots`
  - `organizations:ListChildren`
  - `organizations:DescribeOrganizationalUnit`
  - `organizations:DescribeAccount`

## Usage

1. Open AWS CloudShell in your management or delegated admin account.

2. Upload the script through Cloudshell.

3. Run it:
   ```bash
   python3 aws-org-breakdown.py
   ```

5. To save output to a file:
   ```bash
   python3 aws-org-breakdown.py > org_structure.txt
   ```

## Output Format

```
ROOT: r-xxxx
OU: ExampleOU (ou-xxxx-xxxxxxxx)
  OU: ChildOU (ou-xxxx-xxxxxxxx)
    ACCT: account-name (123456789012) [ACTIVE]
```

## Notes

- Must be run from the **management account** or an account with delegated Organizations access.
- Runtime scales with org size. Large orgs (500+ accounts) may take several minutes due to per-account API calls.
- Suspended accounts are included in output and labeled `[SUSPENDED]`.
- No external dependencies beyond boto3 (included in CloudShell by default).
