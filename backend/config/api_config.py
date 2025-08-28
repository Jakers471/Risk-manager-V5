"""
API Configuration Module
Handles broker API connection settings and endpoints
"""

import os
from typing import Optional
from dataclasses import dataclass


@dataclass
class APIConfig:
    """API configuration settings"""
    base_url: str = "https://api.topstepx.com"
    user_hub_url: str = "https://rtc.topstepx.com/hubs/user"
    market_hub_url: str = "https://rtc.topstepx.com/hubs/market"
    timeout: int = 30
    max_retries: int = 3


@dataclass
class Credentials:
    """API credentials"""
    username: str
    api_key: str
    session_token: Optional[str] = None


class ConfigManager:
    """Manages API configuration and credentials"""
    
    def __init__(self):
        self.api_config = APIConfig()
        self.credentials: Optional[Credentials] = None
    
    def set_credentials(self, username: str, api_key: str) -> None:
        """Set API credentials"""
        self.credentials = Credentials(username=username, api_key=api_key)
    
    def set_session_token(self, token: str) -> None:
        """Set session token after authentication"""
        if self.credentials:
            self.credentials.session_token = token
    
    def get_auth_headers(self) -> dict:
        """Get authentication headers for API requests"""
        headers = {
            'accept': 'text/plain',
            'Content-Type': 'application/json'
        }
        
        if self.credentials and self.credentials.session_token:
            headers['Authorization'] = f'Bearer {self.credentials.session_token}'
        
        return headers
    
    def is_authenticated(self) -> bool:
        """Check if user is authenticated"""
        return (self.credentials is not None and 
                self.credentials.session_token is not None)
    
    def clear_credentials(self) -> None:
        """Clear stored credentials"""
        self.credentials = None


# Global config instance
config_manager = ConfigManager()
