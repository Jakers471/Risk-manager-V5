"""
Risk Groups Module
Handles risk group management and account grouping
"""

from typing import Dict, List, Optional
from ..config.storage import storage_manager


class RiskGroup:
    """Represents a risk group with associated accounts"""
    
    def __init__(self, group_id: str, name: str, description: str = ""):
        self.group_id = group_id
        self.name = name
        self.description = description
        self.account_ids = []
        self.risk_settings = {}  # Placeholder for future risk settings
    
    def add_account(self, account_id: int) -> bool:
        """Add an account to this risk group"""
        if account_id not in self.account_ids:
            self.account_ids.append(account_id)
            return True
        return False
    
    def remove_account(self, account_id: int) -> bool:
        """Remove an account from this risk group"""
        if account_id in self.account_ids:
            self.account_ids.remove(account_id)
            return True
        return False
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for storage"""
        return {
            "group_id": self.group_id,
            "name": self.name,
            "description": self.description,
            "account_ids": self.account_ids,
            "risk_settings": self.risk_settings
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'RiskGroup':
        """Create from dictionary"""
        group = cls(data["group_id"], data["name"], data.get("description", ""))
        group.account_ids = data.get("account_ids", [])
        group.risk_settings = data.get("risk_settings", {})
        return group


class RiskGroupManager:
    """Manages risk groups and their configurations"""
    
    def __init__(self):
        self.groups: Dict[str, RiskGroup] = {}
        self.load_groups()
    
    def create_group(self, name: str, description: str = "") -> str:
        """Create a new risk group"""
        group_id = f"group_{len(self.groups) + 1}"
        group = RiskGroup(group_id, name, description)
        self.groups[group_id] = group
        self.save_groups()
        return group_id
    
    def delete_group(self, group_id: str) -> bool:
        """Delete a risk group"""
        if group_id in self.groups:
            del self.groups[group_id]
            self.save_groups()
            return True
        return False
    
    def get_group(self, group_id: str) -> Optional[RiskGroup]:
        """Get a risk group by ID"""
        return self.groups.get(group_id)
    
    def get_all_groups(self) -> List[RiskGroup]:
        """Get all risk groups"""
        return list(self.groups.values())
    
    def add_account_to_group(self, group_id: str, account_id: int) -> bool:
        """Add an account to a risk group"""
        group = self.get_group(group_id)
        if group:
            success = group.add_account(account_id)
            if success:
                self.save_groups()
            return success
        return False
    
    def remove_account_from_group(self, group_id: str, account_id: int) -> bool:
        """Remove an account from a risk group"""
        group = self.get_group(group_id)
        if group:
            success = group.remove_account(account_id)
            if success:
                self.save_groups()
            return success
        return False
    
    def get_accounts_in_group(self, group_id: str) -> List[int]:
        """Get all account IDs in a group"""
        group = self.get_group(group_id)
        return group.account_ids if group else []
    
    def get_groups_for_account(self, account_id: int) -> List[RiskGroup]:
        """Get all groups that contain a specific account"""
        return [group for group in self.groups.values() if account_id in group.account_ids]
    
    def save_groups(self) -> bool:
        """Save groups to persistent storage"""
        groups_dict = {group_id: group.to_dict() for group_id, group in self.groups.items()}
        return storage_manager.save_risk_groups(groups_dict)
    
    def load_groups(self) -> None:
        """Load groups from persistent storage"""
        groups_dict = storage_manager.load_risk_groups()
        self.groups = {}
        
        for group_id, group_data in groups_dict.items():
            self.groups[group_id] = RiskGroup.from_dict(group_data)


# Global risk group manager instance
risk_group_manager = RiskGroupManager()
