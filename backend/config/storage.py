"""
Storage Module
Handles persistent storage of credentials and settings
"""

import json
import os
from typing import Dict, Optional
from pathlib import Path


class StorageManager:
    """Manages persistent storage of application data"""
    
    def __init__(self):
        self.config_dir = Path.home() / ".trading_risk_manager"
        self.config_file = self.config_dir / "config.json"
        self.credentials_file = self.config_dir / "credentials.json"
        
        # Create config directory if it doesn't exist
        self.config_dir.mkdir(exist_ok=True)
    
    def save_credentials(self, username: str, api_key: str) -> bool:
        """Save credentials to secure storage"""
        try:
            credentials = {
                "username": username,
                "api_key": api_key,
                "saved_at": str(Path().cwd())
            }
            
            with open(self.credentials_file, 'w') as f:
                json.dump(credentials, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error saving credentials: {e}")
            return False
    
    def load_credentials(self) -> Optional[Dict]:
        """Load saved credentials"""
        try:
            if self.credentials_file.exists():
                with open(self.credentials_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading credentials: {e}")
        
        return None
    
    def clear_credentials(self) -> bool:
        """Clear saved credentials"""
        try:
            if self.credentials_file.exists():
                self.credentials_file.unlink()
            return True
        except Exception as e:
            print(f"Error clearing credentials: {e}")
            return False
    
    def save_risk_groups(self, risk_groups: Dict) -> bool:
        """Save risk groups configuration"""
        try:
            config = {
                "risk_groups": risk_groups,
                "updated_at": str(Path().cwd())
            }
            
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Error saving risk groups: {e}")
            return False
    
    def load_risk_groups(self) -> Dict:
        """Load risk groups configuration"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r') as f:
                    data = json.load(f)
                    return data.get("risk_groups", {})
        except Exception as e:
            print(f"Error loading risk groups: {e}")
        
        return {}


# Global storage instance
storage_manager = StorageManager()
