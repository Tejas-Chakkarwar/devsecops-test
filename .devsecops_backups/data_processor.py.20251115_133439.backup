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
        data = pickle.load(f)
    return data


# VULNERABILITY: No SSL verification (MEDIUM)
def fetch_external_data(url):
    """Fetch data from external API"""
    # Disabled SSL verification
    response = requests.get(url, verify=False)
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
    os.system(f"file {filename}")

    return True
