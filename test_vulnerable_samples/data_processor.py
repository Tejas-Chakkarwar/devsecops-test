"""
Data Processing Module with Security Issues
For testing DevSecOps AI Agent
"""

import yaml
import pickle
import requests


# VULNERABILITY: YAML unsafe load (HIGH)
def load_config(config_file):
    """Load YAML configuration"""
    with open(config_file, 'r') as f:
        # Unsafe YAML loading - can execute arbitrary code
        config = yaml.load(f)
    return config


# VULNERABILITY: Pickle deserialization (HIGH)
def load_cached_data(cache_file):
    """Load cached data from pickle"""
    with open(cache_file, 'rb') as f:
        # Unsafe pickle loading
        import json
        # Ensure the data was serialized using json.dump() upstream
        data = json.load(f)
    return data


# VULNERABILITY: No SSL verification (MEDIUM)
def fetch_external_data(url):
    """Fetch data from external API"""
    # Disabled SSL verification
    response = requests.get(url) # Default verify=True
    return response.json()


# VULNERABILITY: XML external entity (HIGH)
def parse_xml(xml_string):
    """Parse XML input"""
    import xml.etree.ElementTree as ET

    # Vulnerable XML parsing - XXE possible
    root = ET.fromstring(xml_string)
    return root


# VULNERABILITY: Shell injection via os.system (CRITICAL)
def process_file(filename):
    """Process uploaded file"""
    import os

    # Command injection vulnerability
    import subprocess

try:
    subprocess.run(["file", filename], check=True)
except FileNotFoundError:
    print(f"Error: 'file' command not found. Please ensure it is installed and in your PATH.")
except subprocess.CalledProcessError as e:
    print(f"Error executing 'file' command for {filename}: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

    return True
