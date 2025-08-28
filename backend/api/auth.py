"""
Authentication Module
Handles broker API authentication and session management
"""

import requests
import json
from typing import Dict, Optional, Tuple
from ..config.api_config import config_manager
from ..config.storage import storage_manager


class AuthManager:
    """Manages authentication with the broker API"""
    
    def __init__(self):
        self.config = config_manager
    
    def login(self, username: str, api_key: str) -> Tuple[bool, str]:
        """
        Authenticate with broker API using username and API key
        
        Returns:
            Tuple[bool, str]: (success, message)
        """
        try:
            # Set credentials
            self.config.set_credentials(username, api_key)
            
            # Prepare login request
            url = f"{self.config.api_config.base_url}/api/Auth/loginKey"
            payload = {
                "userName": username,
                "apiKey": api_key
            }
            headers = self.config.get_auth_headers()
            
            # Make login request
            response = requests.post(
                url, 
                headers=headers, 
                json=payload,
                timeout=self.config.api_config.timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success") and data.get("errorCode") == 0:
                    # Store session token
                    token = data.get("token")
                    if token:
                        self.config.set_session_token(token)
                        # Save credentials for future use
                        storage_manager.save_credentials(username, api_key)
                        return True, "Authentication successful"
                    else:
                        return False, "No token received from API"
                else:
                    error_msg = data.get("errorMessage", "Authentication failed")
                    return False, f"API Error: {error_msg}"
            else:
                return False, f"HTTP Error: {response.status_code}"
                
        except requests.exceptions.RequestException as e:
            return False, f"Connection error: {str(e)}"
        except json.JSONDecodeError:
            return False, "Invalid JSON response from API"
        except Exception as e:
            return False, f"Unexpected error: {str(e)}"
    
    def logout(self) -> None:
        """Clear authentication session"""
        self.config.clear_credentials()
    
    def auto_login(self) -> Tuple[bool, str]:
        """
        Attempt to login using saved credentials
        
        Returns:
            Tuple[bool, str]: (success, message)
        """
        saved_credentials = storage_manager.load_credentials()
        if saved_credentials:
            username = saved_credentials.get("username")
            api_key = saved_credentials.get("api_key")
            if username and api_key:
                return self.login(username, api_key)
        
        return False, "No saved credentials found"
    
    def is_authenticated(self) -> bool:
        """Check if currently authenticated"""
        return self.config.is_authenticated()
    
    def get_session_info(self) -> Dict:
        """Get current session information"""
        if self.config.credentials:
            return {
                "username": self.config.credentials.username,
                "has_token": bool(self.config.credentials.session_token),
                "authenticated": self.config.is_authenticated()
            }
        return {"authenticated": False}


# Global auth instance
auth_manager = AuthManager()
