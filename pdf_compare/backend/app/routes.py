from flask import Blueprint, request, jsonify
import os
import tempfile
from datetime import datetime
# Direct import of your core logic - NO subprocess needed!
from app.core.comparator import compare_documents

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return jsonify({
        "service": "PDF Document Comparator API",
        "status": "running",
        "timestamp": datetime.now().isoformat()
    })

@bp.route('/api/compare', methods=['POST'])
def compare_files():
    """Compare two PDF files and return differences"""
    try:
        if 'file1' not in request.files or 'file2' not in request.files:
            return jsonify({"error": "Missing one or both PDF files"}), 400

        file1 = request.files['file1']
        file2 = request.files['file2']
        
        # Validate file types
        if not file1.filename.lower().endswith('.pdf') or not file2.filename.lower().endswith('.pdf'):
            return jsonify({"error": "Both files must be PDF format"}), 400
        
        # Validate file sizes
        if not file1.filename or not file2.filename:
            return jsonify({"error": "Please select valid files"}), 400

        with tempfile.TemporaryDirectory() as temp_dir:
            path1 = os.path.join(temp_dir, file1.filename)
            path2 = os.path.join(temp_dir, file2.filename)
            file1.save(path1)
            file2.save(path2)

            try:
                # Direct function call - Much faster and more reliable!
                json_output = compare_documents(path1, path2)
                return jsonify(json_output), 200
                
            except Exception as e:
                return jsonify({
                    "error": "Comparison failed", 
                    "details": str(e)
                }), 500
                
    except Exception as e:
        return jsonify({
            "error": "An unexpected error occurred", 
            "details": str(e)
        }), 500

@bp.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy", 
        "service": "PDF Document Comparator",
        "timestamp": datetime.now().isoformat()
    }), 200

@bp.route('/api/version', methods=['GET'])
def version():
    """API version endpoint"""
    return jsonify({
        "version": "1.0.0",
        "api": "PDF Document Comparator",
        "endpoints": [
            "/api/compare - POST - Compare two PDF files",
            "/api/health - GET - Health check",
            "/api/version - GET - API version"
        ]
    }), 200