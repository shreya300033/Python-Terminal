#!/usr/bin/env python3
"""
Test script for Python Terminal
This script tests the terminal's core functionality.
"""

import os
import tempfile
import shutil
from terminal import Terminal

def test_terminal():
    """Test the terminal's core functionality."""
    print("🧪 Testing Python Terminal...")
    
    # Create a temporary directory for testing
    test_dir = tempfile.mkdtemp()
    original_dir = os.getcwd()
    
    try:
        # Change to test directory
        os.chdir(test_dir)
        terminal = Terminal()
        
        # Test basic commands
        tests = [
            ("pwd", lambda r: test_dir in r),
            ("mkdir test_dir", lambda r: "Created directory" in r),
            ("ls", lambda r: "test_dir" in r),
            ("cd test_dir", lambda r: r == ""),
            ("pwd", lambda r: "test_dir" in r),
            ("cd ..", lambda r: r == ""),
            ("echo 'test content' > test.txt", lambda r: "Written to test.txt" in r),
            ("cat test.txt", lambda r: "test content" in r),
            ("cp test.txt test_copy.txt", lambda r: "Copied file" in r),
            ("ls", lambda r: "test.txt" in r and "test_copy.txt" in r),
            ("rm test.txt", lambda r: "Removed file" in r),
            ("ls", lambda r: "test.txt" not in r and "test_copy.txt" in r),
        ]
        
        passed = 0
        total = len(tests)
        
        for command, test_func in tests:
            try:
                result = terminal.execute_command(command)
                if test_func(result):
                    print(f"✅ {command}")
                    passed += 1
                else:
                    print(f"❌ {command} - Unexpected result: {result}")
            except Exception as e:
                print(f"❌ {command} - Error: {e}")
        
        print(f"\nTest Results: {passed}/{total} tests passed")
        
        if passed == total:
            print("🎉 All tests passed!")
        else:
            print("⚠️  Some tests failed")
            
    finally:
        # Cleanup
        os.chdir(original_dir)
        shutil.rmtree(test_dir, ignore_errors=True)

if __name__ == "__main__":
    test_terminal()
