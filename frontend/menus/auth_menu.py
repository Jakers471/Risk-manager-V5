"""
Authentication Menu Module
Handles login interface and credential input
"""

from typing import Tuple
from frontend.ui.terminal import terminal_ui
from backend.api.auth import auth_manager


class AuthMenu:
    """Authentication menu handler"""
    
    def __init__(self):
        self.ui = terminal_ui
    
    def show_login_form(self) -> Tuple[bool, str]:
        """
        Display login form and handle authentication
        
        Returns:
            Tuple[bool, str]: (success, message)
        """
        self.ui.clear_screen()
        self.ui.print_header("Trading Risk Manager - Login")
        
        # Check if already authenticated
        if auth_manager.is_authenticated():
            session_info = auth_manager.get_session_info()
            self.ui.print_status(f"Already logged in as: {session_info['username']}", "success")
            return True, "Already authenticated"
        
        # Get credentials
        print("Enter your broker API credentials:\n")
        
        username = self.ui.get_input("Username")
        if not username:
            return False, "Username is required"
        
        api_key = self.ui.get_password("API Key")
        if not api_key:
            return False, "API Key is required"
        
        # Attempt login
        self.ui.show_loading("Authenticating with broker API")
        success, message = auth_manager.login(username, api_key)
        self.ui.hide_loading()
        
        if success:
            self.ui.print_status(message, "success")
            session_info = auth_manager.get_session_info()
            self.ui.print_status(f"Logged in as: {session_info['username']}", "info")
        else:
            self.ui.print_status(message, "error")
        
        return success, message
    
    def show_logout_confirmation(self) -> bool:
        """
        Show logout confirmation dialog
        
        Returns:
            bool: True if user confirms logout
        """
        if not auth_manager.is_authenticated():
            self.ui.print_status("Not currently logged in", "warning")
            return False
        
        session_info = auth_manager.get_session_info()
        message = f"Logout user: {session_info['username']}?"
        
        if self.ui.confirm_action(message):
            auth_manager.logout()
            self.ui.print_status("Logged out successfully", "success")
            return True
        
        return False
    
    def show_auth_status(self) -> None:
        """Display current authentication status"""
        self.ui.clear_screen()
        self.ui.print_header("Authentication Status")
        
        if auth_manager.is_authenticated():
            session_info = auth_manager.get_session_info()
            self.ui.print_status("✓ Authenticated", "success")
            self.ui.print_status(f"Username: {session_info['username']}", "info")
            self.ui.print_status("Session token: Active", "info")
        else:
            self.ui.print_status("✗ Not authenticated", "error")
            self.ui.print_status("Please login to access broker API", "warning")
        
        self.ui.wait_for_key()
    
    def run_auth_menu(self) -> str:
        """
        Run the authentication menu
        
        Returns:
            str: Next menu to navigate to
        """
        while True:
            self.ui.clear_screen()
            self.ui.print_header("Authentication Menu")
            
            # Check current status
            if auth_manager.is_authenticated():
                session_info = auth_manager.get_session_info()
                self.ui.print_status(f"Logged in as: {session_info['username']}", "success")
                options = [
                    "View Account Information",
                    "Logout",
                    "Back to Main Menu"
                ]
            else:
                self.ui.print_status("Not authenticated", "warning")
                options = [
                    "Login",
                    "Back to Main Menu"
                ]
            
            self.ui.print_menu("Authentication Options", options)
            
            # Handle input
            choice = self.ui.get_input("Select option").strip()
            
            if auth_manager.is_authenticated():
                if choice == "1":
                    return "accounts"
                elif choice == "2":
                    if self.show_logout_confirmation():
                        continue
                elif choice == "3" or choice.lower() == "q":
                    return "main"
            else:
                if choice == "1":
                    success, message = self.show_login_form()
                    if success:
                        self.ui.wait_for_key()
                    else:
                        self.ui.wait_for_key()
                elif choice == "2" or choice.lower() == "q":
                    return "main"
            
            # Invalid choice
            self.ui.print_status("Invalid option", "error")
            self.ui.wait_for_key()


# Global auth menu instance
auth_menu = AuthMenu()
