"""
Accounts Module
Handles account information retrieval from broker API
"""

import requests
import json
from typing import Dict, List, Optional, Tuple
from ..config.api_config import config_manager


class AccountManager:
    """Manages account operations with the broker API"""
    
    def __init__(self):
        self.config = config_manager
    
    def search_accounts(self, only_active: bool = True) -> Tuple[bool, str, List[Dict]]:
        """
        Search for accounts based on criteria
        
        Args:
            only_active: Whether to retrieve only active accounts
            
        Returns:
            Tuple[bool, str, List[Dict]]: (success, message, accounts)
        """
        try:
            if not self.config.is_authenticated():
                return False, "Not authenticated", []
            
            # Prepare request
            url = f"{self.config.api_config.base_url}/api/Account/search"
            payload = {
                "onlyActiveAccounts": only_active
            }
            headers = self.config.get_auth_headers()
            
            # Make request
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=self.config.api_config.timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if data.get("success") and data.get("errorCode") == 0:
                    accounts = data.get("accounts", [])
                    return True, f"Found {len(accounts)} accounts", accounts
                else:
                    error_msg = data.get("errorMessage", "Failed to retrieve accounts")
                    return False, f"API Error: {error_msg}", []
            else:
                return False, f"HTTP Error: {response.status_code} - {response.text}", []
                
        except requests.exceptions.RequestException as e:
            return False, f"Connection error: {str(e)}", []
        except json.JSONDecodeError as e:
            return False, "Invalid JSON response from API", []
        except Exception as e:
            return False, f"Unexpected error: {str(e)}", []
    
    def get_account_summary(self, accounts: List[Dict]) -> Dict:
        """
        Generate summary of account information
        
        Args:
            accounts: List of account dictionaries
            
        Returns:
            Dict: Summary information
        """
        if not accounts:
            return {"total_accounts": 0, "total_balance": 0, "total_equity": 0}
        
        total_balance = sum(acc.get("balance", 0) for acc in accounts)
        total_equity = sum(acc.get("equity", 0) for acc in accounts)
        
        return {
            "total_accounts": len(accounts),
            "total_balance": total_balance,
            "total_equity": total_equity,
            "accounts": accounts
        }
    
    def format_account_display(self, accounts: List[Dict]) -> List[str]:
        """
        Format accounts for display in TUI
        
        Args:
            accounts: List of account dictionaries
            
        Returns:
            List[str]: Formatted account strings
        """
        formatted = []
        for i, account in enumerate(accounts, 1):
            name = account.get("name", "Unknown")
            status = account.get("status", "Unknown")
            balance = account.get("balance", 0)
            equity = account.get("equity", 0)
            
            formatted.append(
                f"{i}. {name} ({status}) - Balance: ${balance:,.2f}, Equity: ${equity:,.2f}"
            )
        
        return formatted


# Global account manager instance
account_manager = AccountManager()
