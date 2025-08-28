"""
Risk Groups Menu Module
Handles risk group management and account grouping
"""

from typing import List, Dict
from frontend.ui.terminal import terminal_ui
from backend.risk.groups import risk_group_manager
from backend.api.accounts import account_manager
from backend.api.auth import auth_manager


class RiskGroupsMenu:
    """Risk groups menu handler"""
    
    def __init__(self):
        self.ui = terminal_ui
    
    def show_create_group_form(self) -> None:
        """Show form to create a new risk group"""
        self.ui.clear_screen()
        self.ui.print_header("Create Risk Group")
        
        print("Enter risk group details:\n")
        
        name = self.ui.get_input("Group Name")
        if not name:
            self.ui.print_status("Group name is required", "error")
            return
        
        description = self.ui.get_input("Description (optional)")
        
        # Create the group
        group_id = risk_group_manager.create_group(name, description)
        self.ui.print_status(f"Risk group '{name}' created successfully", "success")
        self.ui.print_status(f"Group ID: {group_id}", "info")
    
    def show_groups_list(self) -> None:
        """Display list of all risk groups"""
        groups = risk_group_manager.get_all_groups()
        
        if not groups:
            self.ui.print_status("No risk groups found", "warning")
            self.ui.print_status("Create a risk group to get started", "info")
            return
        
        self.ui.print_header("Risk Groups")
        
        for group in groups:
            account_count = len(group.account_ids)
            print(f"{self.ui.term.bold(group.name)} ({group.group_id})")
            if group.description:
                print(f"  Description: {group.description}")
            print(f"  Accounts: {account_count}")
            print()
    
    def show_manage_group_accounts(self) -> None:
        """Manage accounts in a specific group"""
        groups = risk_group_manager.get_all_groups()
        
        if not groups:
            self.ui.print_status("No risk groups found", "warning")
            return
        
        # Show groups for selection
        self.ui.print_header("Select Risk Group")
        for i, group in enumerate(groups, 1):
            account_count = len(group.account_ids)
            print(f"{i}. {group.name} ({account_count} accounts)")
        
        try:
            choice = int(self.ui.get_input("Select group number"))
            if 1 <= choice <= len(groups):
                selected_group = groups[choice - 1]
                self.manage_group_accounts(selected_group)
            else:
                self.ui.print_status("Invalid selection", "error")
        except ValueError:
            self.ui.print_status("Invalid input", "error")
    
    def manage_group_accounts(self, group) -> None:
        """Manage accounts for a specific group"""
        while True:
            self.ui.clear_screen()
            self.ui.print_header(f"Manage Group: {group.name}")
            
            # Show current accounts in group
            current_accounts = []
            if group.account_ids:
                # Get account details from cache
                if hasattr(account_manager, 'search_accounts'):
                    # This is a placeholder - we'll need to get account details
                    for acc_id in group.account_ids:
                        current_accounts.append(f"Account ID: {acc_id}")
            
            if current_accounts:
                print("Current accounts in group:")
                for acc in current_accounts:
                    print(f"  - {acc}")
            else:
                print("No accounts in this group")
            
            print()
            
            # Menu options
            options = [
                "Add Account to Group",
                "Remove Account from Group",
                "Back to Groups List"
            ]
            
            self.ui.print_menu("Group Management", options)
            
            choice = self.ui.get_input("Select option").strip()
            
            if choice == "1":
                self.add_account_to_group(group)
            elif choice == "2":
                self.remove_account_from_group(group)
            elif choice == "3" or choice.lower() == "q":
                break
            else:
                self.ui.print_status("Invalid option", "error")
    
    def add_account_to_group(self, group) -> None:
        """Add an account to the group"""
        # This is a placeholder - we'll need to get available accounts
        self.ui.print_status("Add account functionality coming soon", "info")
        self.ui.print_status("This will show available accounts to add", "info")
    
    def remove_account_from_group(self, group) -> None:
        """Remove an account from the group"""
        if not group.account_ids:
            self.ui.print_status("No accounts in this group", "warning")
            return
        
        # This is a placeholder - we'll need to show accounts to remove
        self.ui.print_status("Remove account functionality coming soon", "info")
        self.ui.print_status("This will show accounts to remove", "info")
    
    def delete_group(self) -> None:
        """Delete a risk group"""
        groups = risk_group_manager.get_all_groups()
        
        if not groups:
            self.ui.print_status("No risk groups found", "warning")
            return
        
        # Show groups for selection
        self.ui.print_header("Delete Risk Group")
        for i, group in enumerate(groups, 1):
            account_count = len(group.account_ids)
            print(f"{i}. {group.name} ({account_count} accounts)")
        
        try:
            choice = int(self.ui.get_input("Select group to delete"))
            if 1 <= choice <= len(groups):
                selected_group = groups[choice - 1]
                
                if self.ui.confirm_action(f"Delete group '{selected_group.name}'?"):
                    if risk_group_manager.delete_group(selected_group.group_id):
                        self.ui.print_status(f"Group '{selected_group.name}' deleted", "success")
                    else:
                        self.ui.print_status("Failed to delete group", "error")
            else:
                self.ui.print_status("Invalid selection", "error")
        except ValueError:
            self.ui.print_status("Invalid input", "error")
    
    def run_risk_groups_menu(self) -> str:
        """
        Run the risk groups menu
        
        Returns:
            str: Next menu to navigate to
        """
        while True:
            self.ui.clear_screen()
            self.ui.print_header("Risk Groups Menu")
            
            # Show current status
            groups = risk_group_manager.get_all_groups()
            self.ui.print_status(f"Total risk groups: {len(groups)}", "info")
            
            # Menu options
            options = [
                "Create New Risk Group",
                "View All Groups",
                "Manage Group Accounts",
                "Delete Risk Group",
                "Back to Main Menu"
            ]
            
            self.ui.print_menu("Risk Group Options", options)
            
            # Handle input
            choice = self.ui.get_input("Select option").strip()
            
            if choice == "1":
                self.show_create_group_form()
            elif choice == "2":
                self.show_groups_list()
            elif choice == "3":
                self.show_manage_group_accounts()
            elif choice == "4":
                self.delete_group()
            elif choice == "5" or choice.lower() == "q":
                return "main"
            else:
                self.ui.print_status("Invalid option", "error")


# Global risk groups menu instance
risk_groups_menu = RiskGroupsMenu()
