#!/usr/bin/env python3
"""
Demo script for Python Terminal
This script demonstrates the terminal's capabilities with automated commands.
"""

import os
import sys
import time
from terminal import Terminal

def demo_terminal():
    """Run a demonstration of the terminal's features."""
    print("🐍 Python Terminal Demo")
    print("=" * 50)
    
    # Create a terminal instance
    terminal = Terminal()
    
    # Demo commands
    demo_commands = [
        "pwd",
        "mkdir demo_folder",
        "echo 'Hello, World!' > demo_file.txt",
        "ls",
        "cat demo_file.txt",
        "cp demo_file.txt demo_folder/",
        "ls demo_folder/",
        "ai create a folder backup and move demo_file.txt into it",
        "ls",
        "ls backup/",
        "monitor",
        "ps",
        "help"
    ]
    
    print("Running demo commands...\n")
    
    for i, command in enumerate(demo_commands, 1):
        print(f"[{i:2d}] {terminal.display_prompt()}{command}")
        result = terminal.execute_command(command)
        if result:
            print(result)
        print()
        time.sleep(0.5)  # Small delay for readability
    
    # Cleanup
    print("Cleaning up demo files...")
    cleanup_commands = [
        "rm -rf demo_folder",
        "rm -rf backup", 
        "rm demo_file.txt"
    ]
    
    for command in cleanup_commands:
        terminal.execute_command(command)
    
    print("\nDemo completed! 🎉")
    print("Run 'python terminal.py' to start the interactive terminal.")

if __name__ == "__main__":
    demo_terminal()
