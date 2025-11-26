#!/usr/bin/env python3
"""
Alternative entry point for the Smart Traffic Management System

This script provides multiple ways to run the application:
- Development mode with debug
- Production mode with Gunicorn
- Custom host and port options
"""

import os
import sys
from app import app

def run_development():
    """Run in development mode with debug enabled"""
    print("Starting Smart Traffic Management System in development mode...")
    print("Access the application at: http://localhost:5000")
    print("Login with: admin / traffic123")
    app.run(host='0.0.0.0', port=5000, debug=True)

def run_production():
    """Run with Gunicorn in production mode"""
    import subprocess
    print("Starting Smart Traffic Management System in production mode...")
    print("Access the application at: http://localhost:5000")
    subprocess.call([
        'gunicorn', 
        '--bind', '0.0.0.0:5000',
        '--workers', '4',
        '--timeout', '120',
        'main:app'
    ])

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'prod':
        run_production()
    else:
        run_development()