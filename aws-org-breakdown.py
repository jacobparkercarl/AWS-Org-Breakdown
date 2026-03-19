#jacob.carl
#3.17.26

import boto3

org = boto3.client('organizations')

def get_children(parent_id, indent=0):
    prefix = "  " * indent
    
    # Get child OUs
    ou_paginator = org.get_paginator('list_children')
    for page in ou_paginator.paginate(ParentId=parent_id, ChildType='ORGANIZATIONAL_UNIT'):
        for ou in page['Children']:
            ou_detail = org.describe_organizational_unit(OrganizationalUnitId=ou['Id'])['OrganizationalUnit']
            print(f"{prefix}OU: {ou_detail['Name']} ({ou['Id']})")
            get_children(ou['Id'], indent + 1)
    
    # Get accounts
    acct_paginator = org.get_paginator('list_children')
    for page in acct_paginator.paginate(ParentId=parent_id, ChildType='ACCOUNT'):
        for acct in page['Children']:
            acct_detail = org.describe_account(AccountId=acct['Id'])['Account']
            status = acct_detail['Status']
            print(f"{prefix}  ACCT: {acct_detail['Name']} ({acct['Id']}) [{status}]")

# Get root
roots = org.list_roots()['Roots']
for root in roots:
    print(f"ROOT: {root['Id']}")
    get_children(root['Id'])