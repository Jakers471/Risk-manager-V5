"""
Main Menu Module
Central navigation hub for the TUI application
"""

from frontend.ui.terminal import terminal_ui
from frontend.menus.auth_menu import auth_menu
from frontend.menus.accounts_menu import accounts_menu
from frontend.menus.risk_groups_menu import risk_groups_menu
from backend.api.auth import auth_manager


class MainMenu:
    """Main menu handler"""
    
    def __init__(self):
        self.ui = terminal_ui
    
    def show_welcome_screen(self) -> None:
        """Display welcome screen with application info"""
        self.ui.clear_screen()
        self.ui.print_header("Trading Risk Manager V5")
        
        print("Welcome to the Trading Risk Manager!")
        print("This application provides risk management for your trading accounts.")
        print()
        
        # Try auto-login first
        if not auth_manager.is_authenticated():
            self.ui.print_status("Attempting auto-login...", "info")
            success, message = auth_manager.auto_login()
            if success:
                self.ui.print_status("Auto-login successful!", "success")
            else:
                self.ui.print_status("Auto-login failed", "warning")
        
        # Show authentication status
        if auth_manager.is_authenticated():
            session_info = auth_manager.get_session_info()
            self.ui.print_status(f"Connected as: {session_info['username']}", "connected")
        else:
            self.ui.print_status("Not connected to broker API", "disconnected")
            self.ui.print_status("Please login to access account information", "info")
        
        print()
    
    def show_main_menu(self) -> str:
        """
        Display main menu and handle navigation
        
        Returns:
            str: Next menu to navigate to
        """
        self.ui.clear_screen()
        self.ui.print_header("Main Menu")
        
        # Show current status
        if auth_manager.is_authenticated():
            session_info = auth_manager.get_session_info()
            self.ui.print_status(f"Connected: {session_info['username']}", "connected")
        else:
            self.ui.print_status("Not connected", "disconnected")
        
        # Menu options
        options = [
            "Authentication",
            "Account Information",
            "Risk Groups",
            "Risk Management",
            "Settings",
            "Exit"
        ]
        
        self.ui.print_menu("Main Options", options)
        
        # Handle input
        choice = self.ui.get_input("Select option").strip()
        
        if choice == "1":
            return "auth"
        elif choice == "2":
            if auth_manager.is_authenticated():
                return "accounts"
            else:
                self.ui.print_status("Please login first", "warning")
                return "auth"
        elif choice == "3":
            if auth_manager.is_authenticated():
                return "risk_groups"
            else:
                self.ui.print_status("Please login first", "warning")
                return "auth"
        elif choice == "4":
            if auth_manager.is_authenticated():
                self.ui.print_status("Risk management features coming soon", "info")
                return "main"
            else:
                self.ui.print_status("Please login first", "warning")
                return "auth"
        elif choice == "5":
            self.ui.print_status("Settings features coming soon", "info")
            return "main"
        elif choice == "6" or choice.lower() == "q":
            return "exit"
        else:
            self.ui.print_status("Invalid option", "error")
            return "main"
    
    def show_exit_confirmation(self) -> bool:
        """
        Show exit confirmation dialog
        
        Returns:
            bool: True if user confirms exit
        """
        self.ui.clear_screen()
        self.ui.print_header("Exit Application")
        
        print("Are you sure you want to exit the Trading Risk Manager?")
        
        if auth_manager.is_authenticated():
            print("Note: You are currently logged in and will be logged out.")
        
        return self.ui.confirm_action("Exit application")
    
    def run(self) -> None:
        """Main application loop"""
        # Show welcome screen
        self.show_welcome_screen()
        
        # Main navigation loop
        current_menu = "main"
        
        while current_menu != "exit":
            if current_menu == "main":
                current_menu = self.show_main_menu()
            elif current_menu == "auth":
                current_menu = auth_menu.run_auth_menu()
            elif current_menu == "accounts":
                current_menu = accounts_menu.run_accounts_menu()
            elif current_menu == "risk_groups":
                current_menu = risk_groups_menu.run_risk_groups_menu()
            else:
                current_menu = "main"
        
        # Handle exit
        if self.show_exit_confirmation():
            if auth_manager.is_authenticated():
                auth_manager.logout()
                self.ui.print_status("Logged out successfully", "success")
            
            self.ui.print_status("Thank you for using Trading Risk Manager!", "success")
            print("Goodbye!")
        else:
            # User cancelled exit, return to main menu
            current_menu = "main"


# Global main menu instance
main_menu = MainMenu()
