from app import db
from datetime import datetime

class ComparisonHistory(db.Model):
    """Model for storing comparison history (for future use)"""
    id = db.Column(db.Integer, primary_key=True)
    file1_name = db.Column(db.String(255), nullable=False)
    file2_name = db.Column(db.String(255), nullable=False)
    comparison_result = db.Column(db.Text, nullable=True)  # JSON string
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<ComparisonHistory {self.file1_name} vs {self.file2_name}>'

class User(db.Model):
    """User model for future authentication"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<User {self.username}>'
