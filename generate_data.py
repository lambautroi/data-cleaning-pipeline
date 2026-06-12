import csv

data = [
    {'id': 1, 'name': 'John Doe', 'email': 'john@example.com', 'signup_date': '2023-01-15', 'age': 25},
    {'id': 2, 'name': 'Jane Smith', 'email': 'jane@test', 'signup_date': '15/01/2023', 'age': 30},
    {'id': 2, 'name': 'Jane Smith', 'email': 'jane@test', 'signup_date': '15/01/2023', 'age': 30},
    {'id': 4, 'name': 'bob johnson', 'email': 'bob@example.com', 'signup_date': 'Jan 16 2023', 'age': 'twenty'},
    {'id': 5, 'name': 'Alice', 'email': 'alice@invalid', 'signup_date': '2023-01-17', 'age': -5},
    {'id': 6, 'name': 'Tom', 'email': 'tom@company.com', 'signup_date': '2023-01-18', 'age': 40},
    {'id': 7, 'name': '  extra spaces  ', 'email': '', 'signup_date': '2023-01-19', 'age': 22}
]

with open('messy_users.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

print("messy_users.csv created.")
