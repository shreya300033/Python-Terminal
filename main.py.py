#!/usr/bin/env python3
"""
Terminal Launcher Script
Provides easy access to the Python Terminal with different modes.
"""

import sys
import argparse
from terminal import Terminal

def main():
    """Main launcher function."""
    parser = argparse.ArgumentParser(
        description='Python Terminal Launcher',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_terminal.py              # Start interactive terminal
  python run_terminal.py --demo       # Run demo
  python run_terminal.py --test       # Run tests
  python run_terminal.py --help       # Show this help
        """
    )
    
    parser.add_argument('--demo', action='store_true', 
                       help='Run terminal demo')
    parser.add_argument('--test', action='store_true', 
                       help='Run terminal tests')
    parser.add_argument('--version', action='version', 
                       version='Python Terminal v1.0')
    
    args = parser.parse_args()
    
    if args.demo:
        print("Starting terminal demo...")
        try:
            from demo import demo_terminal
            demo_terminal()
        except ImportError:
            print("Demo module not found. Make sure demo.py is in the same directory.")
            sys.exit(1)
    elif args.test:
        print("Running terminal tests...")
        try:
            from test_terminal import test_terminal
            test_terminal()
        except ImportError:
            print("Test module not found. Make sure test_terminal.py is in the same directory.")
            sys.exit(1)
    else:
        print("Starting Python Terminal...")
        terminal = Terminal()
        terminal.run()

if __name__ == "__main__":
    main()
