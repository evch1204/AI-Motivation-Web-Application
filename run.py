#!/usr/bin/env python3
"""
AI Motivation Speech Generator - Startup Script
Run this to start the web application
"""

import os
import sys
import subprocess

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = ['flask', 'flask_cors']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing required packages: {', '.join(missing_packages)}")
        print("Install them with: pip install -r requirements.txt")
        return False
    
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def main():
    print("🚀 AI Motivation Speech Generator")
    print("=" * 40)
    
    # Check if dependencies are installed
    if not check_dependencies():
        print("\nWould you like to install dependencies now? (y/n): ", end="")
        response = input().lower().strip()
        
        if response in ['y', 'yes']:
            if not install_dependencies():
                sys.exit(1)
        else:
            print("Please install dependencies manually and try again.")
            sys.exit(1)
    
    # Try to import and run the Flask app
    try:
        from app import app
        
        print("\n✅ All dependencies loaded successfully!")
        print("🌐 Starting web server...")
        print("📱 Open your browser and go to: http://localhost:5000")
        print("⏹️  Press Ctrl+C to stop the server")
        print("-" * 40)
        
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"❌ Error importing app: {e}")
        print("\nThis might be due to missing AI dependencies.")
        print("The app will run in fallback mode with template-based generation.")
        print("\nTo enable full AI functionality, install:")
        print("  pip install torch transformers")
        
        # Try to run anyway (fallback mode)
        try:
            from app import app
            print("\n✅ App loaded in fallback mode!")
            print("🌐 Starting web server...")
            print("📱 Open your browser and go to: http://localhost:5000")
            print("⏹️  Press Ctrl+C to stop the server")
            print("-" * 40)
            
            app.run(debug=True, host='0.0.0.0', port=5000)
            
        except Exception as e2:
            print(f"❌ Failed to start app: {e2}")
            sys.exit(1)
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
