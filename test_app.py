#!/usr/bin/env python3
"""Test script to verify the Flask application can be imported"""

import sys
import os

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

try:
    # Try to import the app to verify it can be loaded
    from app import app
    print("✓ Successfully imported Flask application")
    print(f"✓ Secret key configured: {app.secret_key[:10]}...")
    print(f"✓ Database path: {app.config.get('SQLALCHEMY_DATABASE_URI', 'Using sqlite3 directly')}")
    print("✓ Application is ready for deployment!")
    sys.exit(0)
except Exception as e:
    print(f"✗ Failed to import application: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
