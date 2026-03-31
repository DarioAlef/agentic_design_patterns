"""Example 2: Code with security vulnerabilities."""

import pickle
import subprocess
import os


# SECURITY BUG 1: Unsafe pickle usage
def deserialize_data(data):
    # pickle.loads is unsafe - can execute arbitrary code
    return pickle.loads(data)


# SECURITY BUG 2: Command injection
def execute_command(user_input):
    # User input directly in shell command - allows injection
    result = os.system(f"echo {user_input}")
    return result


# SECURITY BUG 3: Hardcoded credentials
def connect_to_database():
    username = "admin"
    password = "hardcoded_password_123"  # Credentials should never be hardcoded
    # connection logic here
    return f"Connected as {username}"


# SECURITY BUG 4: Insecure random
import random

def generate_token():
    # random is not cryptographically secure
    token = random.randint(1000000, 9999999)
    return str(token)


# SECURITY BUG 5: Path traversal vulnerability
def read_user_file(filename):
    # Doesn't validate/sanitize filename - allows ../../../etc/passwd attacks
    basepath = "/home/users/"
    filepath = basepath + filename
    with open(filepath, 'r') as f:
        return f.read()
