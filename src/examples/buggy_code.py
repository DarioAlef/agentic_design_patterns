"""Example 1: Code with common bugs and issues."""

import sqlite3

# BUG 1: SQL Injection vulnerability
def get_user_data(username):
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    # Vulnerable SQL query - susceptible to injection
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchall()


# BUG 2: Infinite loop
def process_items(items):
    index = 0
    processed = []
    while True:  # Infinite loop - no proper exit condition
        processed.append(items[index] * 2)
        # index is never incremented, will loop forever
    return processed


# BUG 3: Missing null check
def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count  # Division by zero if numbers is empty


# BUG 4: Resource leak
def read_file(filepath):
    f = open(filepath, 'r')
    content = f.read()
    return content  # File never closed


# BUG 5: Type confusion
def process_data(value):
    result = value + " items"  # Assumes value is string, but could be int
    return result
