"""
Accounts Menu Module
Handles account information display and management
"""

from typing import List, Dict
from frontend.ui.terminal import terminal_ui
from backend.api.accounts import account_manager
from backend.api.auth import auth_manager


class AccountsMenu:
    """Accounts menu handler"""
    
    def __init__(self):
        self.ui = terminal_ui
        self.accounts_cache = []
        self.last_refresh = None
    
    def refresh_accounts(self) -> bool:
        """
        Refresh account data from API
        
        Returns:
            bool: True if successful
        """
        if not auth_manager.is_authenticated():
            self.ui.print_status("Not authenticated", "error")
            return False
        
        self.ui.show_loading("Fetching account information")
        success, message, accounts = account_manager.search_accounts(only_active=True)
        self.ui.hide_loading()
        
        if success:
            self.accounts_cache = accounts
            self.ui.print_status(message, "success")
            return True
        else:
            self.ui.print_status(message, "error")
            return False
    
    def show_accounts_list(self) -> None:
        """Display list of accounts"""
        if not self.accounts_cache:
            self.ui.print_status("No account data available", "warning")
            self.ui.print_status("Use 'Refresh Accounts' to fetch data", "info")
            return
        
        # Format accounts for display
        formatted_accounts = account_manager.format_account_display(self.accounts_cache)
        
        self.ui.print_header("Account Information")
        
        for account_line in formatted_accounts:
            print(account_line)
        
        # Show summary
        summary = account_manager.get_account_summary(self.accounts_cache)
        print(f"\n{self.ui.term.bold('Summary:')}")
        print(f"Total Accounts: {summary['total_accounts']}")
        print(f"Total Balance: ${summary['total_balance']:,.2f}")
        print(f"Total Equity: ${summary['total_equity']:,.2f}")
    
    def show_accounts_table(self) -> None:
        """Display accounts in table format"""
        if not self.accounts_cache:
            self.ui.print_status("No account data available", "warning")
            return
        
        headers = ["ID", "Name", "Status", "Balance", "Equity", "Margin", "Free Margin"]
        rows = []
        
        for account in self.accounts_cache:
            rows.append([
                str(account.get("id", "N/A")),
                account.get("name", "Unknown"),
                account.get("status", "Unknown"),
                f"${account.get('balance', 0):,.2f}",
                f"${account.get('equity', 0):,.2f}",
                f"${account.get('margin', 0):,.2f}",
                f"${account.get('freeMargin', 0):,.2f}"
            ])
        
        self.ui.print_header("Account Details")
        self.ui.print_table(headers, rows)
    
    def show_account_details(self, account_index: int) -> None:
        """Show detailed information for a specific account"""
        if not self.accounts_cache or account_index < 0 or account_index >= len(self.accounts_cache):
            self.ui.print_status("Invalid account selection", "error")
            return
        
        account = self.accounts_cache[account_index]
        
        self.ui.print_header(f"Account Details - {account.get('name', 'Unknown')}")
        
        details = [
            ("Account ID", str(account.get("id", "N/A"))),
            ("Name", account.get("name", "Unknown")),
            ("Status", account.get("status", "Unknown")),
            ("Balance", f"${account.get('balance', 0):,.2f}"),
            ("Equity", f"${account.get('equity', 0):,.2f}"),
            ("Margin", f"${account.get('margin', 0):,.2f}"),
            ("Free Margin", f"${account.get('freeMargin', 0):,.2f}")
        ]
        
        for label, value in details:
            print(f"{self.ui.term.bold(label)}: {value}")
    
    def run_accounts_menu(self) -> str:
        """
        Run the accounts menu
        
        Returns:
            str: Next menu to navigate to
        """
        while True:
            self.ui.clear_screen()
            self.ui.print_header("Accounts Menu")
            
            # Check authentication
            if not auth_manager.is_authenticated():
                self.ui.print_status("Not authenticated - please login first", "error")
                self.ui.wait_for_key()
                return "auth"
            
            # Show current status
            if self.accounts_cache:
                summary = account_manager.get_account_summary(self.accounts_cache)
                self.ui.print_status(f"Loaded {summary['total_accounts']} accounts", "info")
            else:
                self.ui.print_status("No account data loaded", "warning")
            
            # Menu options
            options = [
                "Refresh Accounts",
                "View Accounts List",
                "View Accounts Table",
                "View Account Details",
                "Back to Main Menu"
            ]
            
            self.ui.print_menu("Account Options", options)
            
            # Handle input
            choice = self.ui.get_input("Select option").strip()
            
            if choice == "1":
                self.refresh_accounts()
                self.ui.wait_for_key()
            elif choice == "2":
                self.show_accounts_list()
                self.ui.wait_for_key()
            elif choice == "3":
                self.show_accounts_table()
                self.ui.wait_for_key()
            elif choice == "4":
                if self.accounts_cache:
                    self.show_accounts_list()
                    account_choice = self.ui.get_input("Select account number")
                    try:
                        account_index = int(account_choice) - 1
                        self.show_account_details(account_index)
                    except (ValueError, IndexError):
                        self.ui.print_status("Invalid account number", "error")
                    self.ui.wait_for_key()
                else:
                    self.ui.print_status("No accounts available", "warning")
                    self.ui.wait_for_key()
            elif choice == "5" or choice.lower() == "q":
                return "main"
            else:
                self.ui.print_status("Invalid option", "error")
                self.ui.wait_for_key()


# Global accounts menu instance
accounts_menu = AccountsMenu()
