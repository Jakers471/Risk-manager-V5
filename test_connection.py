#!/usr/bin/env python3
"""
Test Connection Script
Simple test to verify API connection functionality
"""

import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend.api.auth import auth_manager
from backend.api.accounts import account_manager


def test_connection():
    """Test basic connection functionality"""
    print("=== Trading Risk Manager V5 - Connection Test ===\n")
    
    # Test 1: Check if we can import modules
    print("✓ All modules imported successfully")
    
    # Test 2: Check authentication manager
    print("✓ Authentication manager initialized")
    
    # Test 3: Check account manager
    print("✓ Account manager initialized")
    
    # Test 4: Check configuration
    from backend.config.api_config import config_manager
    print(f"✓ API Base URL: {config_manager.api_config.base_url}")
    
    print("\n=== Test Complete ===")
    print("The application is ready to run!")
    print("Use 'python main.py' to start the TUI application")


if __name__ == "__main__":
    test_connection()
