"""
Smart Traffic Management System Setup Script

Run this to install all dependencies and set up the project.
"""

import subprocess
import sys
import os

def install_packages():
    """Install required packages"""
    packages = [
        "Flask==3.0.0",
        "Flask-Login==0.6.3", 
        "Werkzeug==3.0.1",
        "pandas==2.1.4",
        "numpy==1.26.2",
        "scikit-learn==1.3.2",
        "plotly==5.17.0",
        "joblib==1.3.2",
        "gunicorn==21.2.0"
    ]
    
    print("Installing required packages...")
    for package in packages:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✓ Installed {package}")
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {package}")
    
    print("\nSetup complete! You can now run the application with:")
    print("python main.py")

if __name__ == "__main__":
    install_packages()