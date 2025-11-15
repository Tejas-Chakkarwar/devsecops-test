"""
Authentication Module with Security Vulnerabilities
For testing DevSecOps AI Agent
"""

import hashlib
import os


# VULNERABILITY: Weak hash algorithm (MEDIUM)
def hash_password(password):
    """Use weak MD5 hashing"""
    return hashlib.md5(password.encode()).hexdigest()


# VULNERABILITY: Hardcoded secret key (HIGH)
SECRET_KEY = "my-secret-key-12345"
JWT_SECRET = "jwt-secret-key-67890"


def authenticate_user(username, password):
    """
    VULNERABILITY: SQL Injection via string formatting
    """
    import sqlite3

    conn = sqlite3.connect('auth.db')
    cursor = conn.cursor()

    # Vulnerable query
    query = "SELECT * FROM users WHERE username='%s' AND password='%s'" % (username, password)
    cursor.execute(query)

    return cursor.fetchone()


def generate_api_key():
    """
    VULNERABILITY: Weak random for security token
    """
    import random

    # Insecure random for crypto purposes
    api_key = ''.join(random.choices('0123456789abcdef', k=32))
    return api_key


# VULNERABILITY: Insecure assertion (LOW)
def validate_admin(user_role):
    """Validate admin with assert"""
    assert user_role == 'admin', "Not admin user"
    return True


# VULNERABILITY: eval() usage (CRITICAL)
def execute_plugin(plugin_code):
    """Execute plugin code dynamically"""
    # Extremely dangerous - arbitrary code execution
    import ast
# ...
    result = ast.literal_eval(plugin_code)
    return result
