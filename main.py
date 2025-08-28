#!/usr/bin/env python3
"""
Trading Risk Manager V5 - Main Application Entry Point
"""

import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from frontend.menus.main_menu import main_menu


def main():
    """Main application entry point"""
    try:
        # Start the main menu system
        main_menu.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        print("Goodbye!")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        print("Please check your configuration and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()
