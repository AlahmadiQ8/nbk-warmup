"""
Database operations module for Events Tracking System
Provides common database operations for managing events and attendees
"""

import os
import pyodbc
from datetime import datetime
from typing import Optional, List, Dict, Any, Union
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class DatabaseConnection:
    """Manages database connection and operations"""
    
    def __init__(self):
        self.connection_string = os.getenv('CONNECTION_STRING')
        if not self.connection_string:
            raise ValueError("CONNECTION_STRING not found in environment variables")
        self.connection = None
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = pyodbc.connect(self.connection_string)
            return True
        except pyodbc.Error as e:
            print(f"Error connecting to database: {e}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            self.connection = None
    
    def execute_query(self, query: str, params: Optional[tuple] = None) -> List[Dict[str, Any]]:
        """Execute a SELECT query and return results"""
        if not self.connection:
            raise ValueError("No active database connection")
        
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            # Get column names
            columns = [column[0] for column in cursor.description]
            
            # Fetch all rows and convert to list of dictionaries
            rows = cursor.fetchall()
            results = []
            for row in rows:
                results.append(dict(zip(columns, row)))
            
            cursor.close()
            return results
        except pyodbc.Error as e:
            print(f"Error executing query: {e}")
            return []
    
    def execute_non_query(self, query: str, params: Optional[tuple] = None) -> bool:
        """Execute INSERT, UPDATE, or DELETE query"""
        if not self.connection:
            raise ValueError("No active database connection")
        
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            self.connection.commit()
            cursor.close()
            return True
        except pyodbc.Error as e:
            print(f"Error executing non-query: {e}")
            self.connection.rollback()
            return False

