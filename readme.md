# Google Workspace Admin Role Enumerator

This Python script enumerates all users in your Google Workspace domain who have assigned admin roles. It displays a summary in the console and can export spreadsheet-ready CSV data for detailed filtering.

## Features

- Lists all users with assigned admin roles in Google Workspace.
- Console output shows user’s full name, email, and their assigned admin roles.
- Optionally exports a CSV with each admin role as its own TRUE/FALSE column.
- Uses service account authentication and supports domain-wide delegation.

## Prerequisites

1. **Google Cloud Project**  
   Enable the [Admin SDK Directory API](https://console.cloud.google.com/apis/library/admin.googleapis.com) for your project.

2. **Service Account**  
   Create a service account and download the JSON key.

3. **Domain-Wide Delegation**  
   - Enable domain-wide delegation for the service account.
   - Grant the following OAuth scopes in your Workspace Admin Console:
     - `https://www.googleapis.com/auth/admin.directory.user.readonly`
     - `https://www.googleapis.com/auth/admin.directory.rolemanagement.readonly`

4. **Super Admin Email**  
   Identify a Google Workspace super admin email (must have admin API privilege).

## Python & pip Dependencies

This script requires **Python 3.7 or newer** and the following pip packages:

```
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

### Dependency List (as of 2025)

- `google-api-python-client` (v2.x or later)
- `google-auth-httplib2`
- `google-auth-oauthlib`

These packages are available on PyPI and can be installed globally or in a virtual environment.

If you prefer a requirements file, save this as `requirements.txt`:

```
google-api-python-client>=2.0.0
google-auth-httplib2
google-auth-oauthlib
```

Then install with:

```
pip install -r requirements.txt
```

**Python 3.7 or higher is required.**  
Check your installed version with:

```
python --version
```

## Setup

Edit your script with these lines:

```
SERVICE_ACCOUNT_FILE = 'path/to/service_account.json.cred'
DELEGATED_ADMIN = 'admin@example.com'
```

## Usage

Print a readable summary to the console:

```
python enum-admin-user-roles.py
```

Print the summary and export a CSV:

```
python enum-admin-user-roles.py --csv
```

## Example Output

**Console:**
```
Admin Users in Google Workspace:

Jane Doe (jane.doe@example.com): Super Admin, Groups Admin
John Smith (john.smith@example.com): User Management Admin
...
```

**CSV (`admins.csv`):**

| Full Name   | Email                  | Admin Roles                 | Super Admin | Groups Admin | User Management Admin | ... |
|-------------|------------------------|-----------------------------|-------------|--------------|----------------------|-----|
| Jane Doe    | jane.doe@example.com   | Super Admin;Groups Admin    | TRUE        | TRUE         | FALSE                | ... |
| John Smith  | john.smith@example.com | User Management Admin       | FALSE       | FALSE        | TRUE                 | ... |

- The "Admin Roles" column is semicolon-separated.
- Each admin role is a TRUE/FALSE column for spreadsheet filtering.

## References

- [Google Admin SDK Directory API Python Quickstart](https://developers.google.com/workspace/admin/directory/v1/quickstart/python)
- [Directory API: roles.list](https://developers.google.com/workspace/admin/directory/reference/rest/v1/roles/list)
- [Directory API: roleAssignments.list](https://developers.google.com/workspace/admin/directory/reference/rest/v1/roleAssignments/list)

---

```
