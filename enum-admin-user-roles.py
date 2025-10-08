import argparse
import csv
from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = [
    'https://www.googleapis.com/auth/admin.directory.user.readonly',
    'https://www.googleapis.com/auth/admin.directory.rolemanagement.readonly',
]


SERVICE_ACCOUNT_FILE = "service-account.json.cred"  # Update this path
DELEGATED_ADMIN = "LOL YOU FORGOT TO CHANGE ME"  # Update to your super admin email


def get_service():
    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE, scopes=SCOPES)
    return build('admin', 'directory_v1', credentials=credentials.with_subject(DELEGATED_ADMIN))

def get_roles(service):
    roles = {}
    request = service.roles().list(customer='my_customer')
    while request:
        response = request.execute()
        for role in response.get('items', []):
            roles[role['roleId']] = role['roleName']
        request = service.roles().list_next(request, response)
    return roles

def get_users(service):
    users = []
    page_token = None
    while True:
        response = service.users().list(customer='my_customer', maxResults=500, pageToken=page_token).execute()
        users.extend(response.get('users', []))
        page_token = response.get('nextPageToken')
        if not page_token:
            break
    return users

def get_user_roles(service, email):
    result = service.roleAssignments().list(customer='my_customer', userKey=email).execute()
    return set(role['roleId'] for role in result.get('items', []))

def write_csv(filename, headers, rows):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)

def print_summary(users, roles_map, service):
    print("Admin Users and their Roles:\n")
    for user in users:
        email = user['primaryEmail']
        name = user.get('name', {}).get('fullName', '')
        assigned_roles = get_user_roles(service, email)
        assigned_names = [roles_map.get(role_id, role_id) for role_id in assigned_roles]
        if assigned_names:
            print(f"{name} ({email})\n  Roles: {', '.join(assigned_names)}\n")

def main():
    parser = argparse.ArgumentParser(description='Enumerate Google Workspace admins and roles')
    parser.add_argument('--csv', action='store_true', help='Export to CSV file')
    args = parser.parse_args()

    service = get_service()
    roles_map = get_roles(service)
    users = get_users(service)

    # Print summary format to console always
    print_summary(users, roles_map, service)

    # If CSV flag is requested, output spreadsheet-compatible format
    if args.csv:
        headers = ['Full Name', 'Email', 'Admin Roles'] + list(roles_map.values())
        rows = []
        for user in users:
            email = user['primaryEmail']
            name = user.get('name', {}).get('fullName', '')
            assigned_roles = get_user_roles(service, email)
            assigned_names = [roles_map.get(role_id, role_id) for role_id in assigned_roles]
            assigned_col = ";".join(assigned_names)
            role_cols = ['TRUE' if role_id in assigned_roles else 'FALSE' for role_id in roles_map.keys()]
            rows.append([name, email, assigned_col] + role_cols)
        write_csv('admins.csv', headers, rows)
        print('Exported to admins.csv')

if __name__ == '__main__':
    main()
