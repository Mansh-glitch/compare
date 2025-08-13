#!/usr/bin/env python3
"""
PDF Document Comparator - Main Application Entry Point
"""

import os
from app import create_app

# Determine configuration
config_name = os.environ.get('FLASK_CONFIG', 'development')
app = create_app(config_name)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = config_name == 'development'
    
    print(f"🚀 Starting PDF Document Comparator API...")
    print(f"📍 Configuration: {config_name}")
    print(f"🌐 Running on: http://0.0.0.0:{port}")
    print(f"🔧 Debug mode: {debug}")
    
    app.run(
        host='0.0.0.0', 
        port=port, 
        debug=debug
    )
