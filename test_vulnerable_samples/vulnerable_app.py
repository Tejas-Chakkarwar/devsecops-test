"""
Intentionally Vulnerable Web Application
For testing DevSecOps AI Agent

This file contains MULTIPLE security vulnerabilities for demonstration:
- SQL Injection (HIGH)
- Command Injection (CRITICAL)
- Hard-coded credentials (MEDIUM)
- Insecure random (LOW)
- Insecure deserialization (HIGH)
"""

import os
import pickle
import sqlite3
import random
import subprocess

# VULNERABILITY 1: Hard-coded credentials (MEDIUM severity)
DATABASE_PASSWORD = "admin123"
API_KEY = "sk-1234567890abcdef"
SECRET_TOKEN = "super_secret_token_123"


def get_user_data(username):
    """
    VULNERABILITY 2: SQL Injection (HIGH severity)
    User input is directly concatenated into SQL query
    """
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Vulnerable SQL query - no parameterization
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)

    result = cursor.fetchall()
    conn.close()
    return result


def execute_command(user_input):
    """
    VULNERABILITY 3: Command Injection (CRITICAL severity)
    User input is passed directly to shell command
    """
    # Vulnerable - allows arbitrary command execution
    result = subprocess.call(["echo", user_input])
    return result


def generate_session_token():
    """
    VULNERABILITY 4: Insecure Random (LOW severity)
    Using standard random instead of secrets module
    """
    # Insecure random - predictable
    token = random.randint(1000, 9999)
    return str(token)


def load_user_data(serialized_data):
    """
    VULNERABILITY 5: Insecure Deserialization (HIGH severity)
    Pickle can execute arbitrary code
    """
    # Vulnerable - pickle deserialization
    import json

# ...

try:
    user_data = json.loads(serialized_data)
except json.JSONDecodeError:
    # Log the error and handle invalid JSON data gracefully
    # For example, return an error response or raise a specific exception
    raise ValueError("Received invalid JSON data.")
# IMPORTANT: Further validation of the structure and content of 'user_data' should follow here.
# Example: if not isinstance(user_data, dict) or 'expected_key' not in user_data: ...
    return user_data


def check_admin(password):
    """
    VULNERABILITY 6: Hardcoded comparison (MEDIUM severity)
    Password comparison with hardcoded value
    """
    # Hardcoded password check
    if password == "admin123":
        return True
    return False


def create_temp_file(filename):
    """
    VULNERABILITY 7: Insecure temp file (MEDIUM severity)
    Temp file creation in predictable location
    """
    # Insecure temp file
    temp_path = f"/tmp/{filename}"
    with open(temp_path, 'w') as f:
        f.write("sensitive data")
    return temp_path


# VULNERABILITY 8: Debug mode enabled (LOW severity)
DEBUG = True

if __name__ == "__main__":
    print("Vulnerable Application Running...")
    print(f"Database Password: {DATABASE_PASSWORD}")

    # Test vulnerabilities
    user = get_user_data("admin' OR '1'='1")
    print(f"User data: {user}")

    token = generate_session_token()
    print(f"Session token: {token}")
