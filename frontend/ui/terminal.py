"""
Terminal UI Base Module
Provides base terminal interface functionality
"""

import os
import sys
from typing import List, Optional
from blessed import Terminal


class TerminalUI:
    """Base terminal UI class"""
    
    def __init__(self):
        self.term = Terminal()
        self.current_menu = "main"
        self.menu_stack = []
    
    def clear_screen(self) -> None:
        """Clear the terminal screen"""
        print(self.term.clear())
    
    def print_header(self, title: str) -> None:
        """Print a formatted header"""
        # Use ANSI color codes directly for guaranteed yellow color
        yellow_bold = "\033[1;33m"  # Bold yellow
        reset = "\033[0m"           # Reset color
        
        print(f"{yellow_bold}\n{'='*60}{reset}")
        print(f"{yellow_bold}  {title}{reset}")
        print(f"{yellow_bold}{'='*60}\n{reset}")
    
    def print_status(self, message: str, status_type: str = "info") -> None:
        """Print a status message with color coding"""
        if status_type == "success":
            print(self.term.green(f"✓ {message}"))
        elif status_type == "error":
            print(self.term.red(f"✗ {message}"))
        elif status_type == "warning":
            print(self.term.yellow(f"⚠ {message}"))
        elif status_type == "connected":
            print(self.term.green(f"🟢 {message}"))
        elif status_type == "disconnected":
            print(self.term.red(f"🔴 {message}"))
        else:
            print(self.term.blue(f"ℹ {message}"))
    
    def print_menu(self, title: str, options: List[str], current: int = 0) -> None:
        """Print a menu with options"""
        print(self.term.bold(f"\n{title}:\n"))
        
        for i, option in enumerate(options):
            if i == current:
                print(self.term.bold_white_on_blue(f"  {i+1}. {option}"))
            else:
                print(f"  {i+1}. {option}")
        
        print(f"\n{self.term.dim('Use arrow keys to navigate, Enter to select, q to quit')}")
    
    def get_input(self, prompt: str) -> str:
        """Get user input with a prompt"""
        return input(f"{prompt}: ").strip()
    
    def get_password(self, prompt: str) -> str:
        """Get password input (hidden)"""
        import getpass
        return getpass.getpass(f"{prompt}: ").strip()
    
    def wait_for_key(self, message: str = "Press any key to continue...") -> None:
        """Wait for user to press a key"""
        print(f"\n{self.term.dim(message)}")
        with self.term.cbreak():
            self.term.inkey()
    
    def print_table(self, headers: List[str], rows: List[List[str]]) -> None:
        """Print a formatted table"""
        if not rows:
            print("No data to display")
            return
        
        # Calculate column widths
        col_widths = []
        for i, header in enumerate(headers):
            max_width = len(header)
            for row in rows:
                if i < len(row):
                    max_width = max(max_width, len(str(row[i])))
            col_widths.append(max_width + 2)
        
        # Print header
        header_line = "  ".join(header.ljust(width) for header, width in zip(headers, col_widths))
        print(self.term.bold(header_line))
        print("-" * len(header_line))
        
        # Print rows
        for row in rows:
            row_line = "  ".join(str(cell).ljust(width) for cell, width in zip(row, col_widths))
            print(row_line)
    
    def show_loading(self, message: str) -> None:
        """Show a loading message"""
        print(f"{self.term.blue(message)}...", end="", flush=True)
    
    def hide_loading(self) -> None:
        """Hide loading message"""
        print()  # New line after loading
    
    def confirm_action(self, message: str) -> bool:
        """Ask for user confirmation"""
        response = self.get_input(f"{message} (y/N): ").lower()
        return response in ['y', 'yes']


# Global terminal UI instance
terminal_ui = TerminalUI()
