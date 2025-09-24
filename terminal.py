#!/usr/bin/env python3
"""
Python-Based Command Terminal
A fully functioning terminal with Python backend supporting file operations,
directory navigation, process checks, and AI-powered natural language queries.
"""

import os
import sys
import subprocess
import shutil
import platform
import psutil
import readline
import json
import re
from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime
import argparse


class Terminal:
    """Main terminal class that handles command execution and interface."""
    
    def __init__(self):
        self.current_dir = os.getcwd()
        self.command_history = []
        self.history_file = os.path.join(os.path.expanduser("~"), ".python_terminal_history")
        self.load_history()
        self.setup_autocomplete()
        
    def setup_autocomplete(self):
        """Setup command auto-completion."""
        readline.set_completer(self.completer)
        readline.parse_and_bind("tab: complete")
        readline.set_completer_delims(" \t\n")
        
    def completer(self, text, state):
        """Auto-completion function for commands and file paths."""
        options = []
        
        # Command completion
        commands = ['ls', 'cd', 'pwd', 'mkdir', 'rm', 'cp', 'mv', 'cat', 'echo', 
                   'ps', 'top', 'kill', 'clear', 'history', 'help', 'exit', 'quit',
                   'ai', 'monitor', 'find', 'grep', 'chmod', 'chown']
        
        for cmd in commands:
            if cmd.startswith(text):
                options.append(cmd)
        
        # File/directory completion
        if ' ' in readline.get_line_buffer():
            # Complete file/directory names
            line = readline.get_line_buffer()
            parts = line.split()
            if len(parts) > 1:
                prefix = parts[-1]
                dir_path = os.path.dirname(prefix) if os.path.dirname(prefix) else '.'
                base_name = os.path.basename(prefix)
                
                try:
                    for item in os.listdir(dir_path):
                        if item.startswith(base_name):
                            full_path = os.path.join(dir_path, item)
                            if os.path.isdir(full_path):
                                options.append(full_path + '/')
                            else:
                                options.append(full_path)
                except (OSError, PermissionError):
                    pass
        
        if state < len(options):
            return options[state]
        return None
    
    def load_history(self):
        """Load command history from file."""
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r') as f:
                    for line in f:
                        self.command_history.append(line.strip())
        except Exception:
            pass
    
    def save_history(self):
        """Save command history to file."""
        try:
            with open(self.history_file, 'w') as f:
                for cmd in self.command_history[-100:]:  # Keep last 100 commands
                    f.write(cmd + '\n')
        except Exception:
            pass
    
    def display_prompt(self):
        """Display the terminal prompt."""
        user = os.getenv('USER', os.getenv('USERNAME', 'user'))
        hostname = platform.node()
        cwd = os.path.basename(self.current_dir) if self.current_dir != '/' else '/'
        return f"{user}@{hostname}:{cwd}$ "
    
    def execute_command(self, command: str) -> str:
        """Execute a command and return the output."""
        if not command.strip():
            return ""
        
        # Add to history
        self.command_history.append(command)
        
        parts = command.strip().split()
        cmd = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []
        
        try:
            if cmd == 'ls':
                return self.cmd_ls(args)
            elif cmd == 'cd':
                return self.cmd_cd(args)
            elif cmd == 'pwd':
                return self.cmd_pwd()
            elif cmd == 'mkdir':
                return self.cmd_mkdir(args)
            elif cmd == 'rm':
                return self.cmd_rm(args)
            elif cmd == 'cp':
                return self.cmd_cp(args)
            elif cmd == 'mv':
                return self.cmd_mv(args)
            elif cmd == 'cat':
                return self.cmd_cat(args)
            elif cmd == 'echo':
                return self.cmd_echo(args)
            elif cmd == 'ps':
                return self.cmd_ps(args)
            elif cmd == 'top':
                return self.cmd_top(args)
            elif cmd == 'kill':
                return self.cmd_kill(args)
            elif cmd == 'clear':
                return self.cmd_clear()
            elif cmd == 'history':
                return self.cmd_history(args)
            elif cmd == 'help':
                return self.cmd_help()
            elif cmd == 'ai':
                return self.cmd_ai(' '.join(args))
            elif cmd == 'monitor':
                return self.cmd_monitor()
            elif cmd == 'find':
                return self.cmd_find(args)
            elif cmd == 'grep':
                return self.cmd_grep(args)
            elif cmd == 'chmod':
                return self.cmd_chmod(args)
            elif cmd == 'chown':
                return self.cmd_chown(args)
            elif cmd in ['exit', 'quit']:
                return "exit"
            else:
                # Try to execute as system command
                return self.execute_system_command(command)
                
        except Exception as e:
            return f"Error: {str(e)}"
    
    def cmd_ls(self, args: List[str]) -> str:
        """List directory contents."""
        path = args[0] if args else self.current_dir
        
        try:
            items = os.listdir(path)
            items.sort()
            
            result = []
            for item in items:
                item_path = os.path.join(path, item)
                if os.path.isdir(item_path):
                    result.append(f"📁 {item}/")
                else:
                    size = os.path.getsize(item_path)
                    result.append(f"📄 {item} ({size} bytes)")
            
            return '\n'.join(result) if result else "Directory is empty"
            
        except FileNotFoundError:
            return f"Error: Directory '{path}' not found"
        except PermissionError:
            return f"Error: Permission denied to access '{path}'"
    
    def cmd_cd(self, args: List[str]) -> str:
        """Change directory."""
        if not args:
            new_dir = os.path.expanduser("~")
        else:
            new_dir = args[0]
        
        try:
            if os.path.isabs(new_dir):
                os.chdir(new_dir)
            else:
                os.chdir(os.path.join(self.current_dir, new_dir))
            
            self.current_dir = os.getcwd()
            return ""
            
        except FileNotFoundError:
            return f"Error: Directory '{new_dir}' not found"
        except PermissionError:
            return f"Error: Permission denied to access '{new_dir}'"
    
    def cmd_pwd(self) -> str:
        """Print working directory."""
        return self.current_dir
    
    def cmd_mkdir(self, args: List[str]) -> str:
        """Create directory."""
        if not args:
            return "Error: mkdir requires a directory name"
        
        for dir_name in args:
            try:
                os.makedirs(dir_name, exist_ok=True)
                return f"Created directory: {dir_name}"
            except Exception as e:
                return f"Error creating directory '{dir_name}': {str(e)}"
    
    def cmd_rm(self, args: List[str]) -> str:
        """Remove files or directories."""
        if not args:
            return "Error: rm requires file or directory name"
        
        results = []
        for item in args:
            try:
                if os.path.isdir(item):
                    shutil.rmtree(item)
                    results.append(f"Removed directory: {item}")
                else:
                    os.remove(item)
                    results.append(f"Removed file: {item}")
            except FileNotFoundError:
                results.append(f"Error: '{item}' not found")
            except Exception as e:
                results.append(f"Error removing '{item}': {str(e)}")
        
        return '\n'.join(results)
    
    def cmd_cp(self, args: List[str]) -> str:
        """Copy files or directories."""
        if len(args) < 2:
            return "Error: cp requires source and destination"
        
        src, dst = args[0], args[1]
        try:
            if os.path.isdir(src):
                shutil.copytree(src, dst)
                return f"Copied directory '{src}' to '{dst}'"
            else:
                shutil.copy2(src, dst)
                return f"Copied file '{src}' to '{dst}'"
        except Exception as e:
            return f"Error copying '{src}' to '{dst}': {str(e)}"
    
    def cmd_mv(self, args: List[str]) -> str:
        """Move or rename files or directories."""
        if len(args) < 2:
            return "Error: mv requires source and destination"
        
        src, dst = args[0], args[1]
        try:
            shutil.move(src, dst)
            return f"Moved '{src}' to '{dst}'"
        except Exception as e:
            return f"Error moving '{src}' to '{dst}': {str(e)}"
    
    def cmd_cat(self, args: List[str]) -> str:
        """Display file contents."""
        if not args:
            return "Error: cat requires a filename"
        
        try:
            with open(args[0], 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return f"Error: File '{args[0]}' not found"
        except Exception as e:
            return f"Error reading file '{args[0]}': {str(e)}"
    
    def cmd_echo(self, args: List[str]) -> str:
        """Echo text or write to file."""
        if not args:
            return ""
        
        # Check for file redirection
        if '>' in args:
            try:
                # Find the redirection operator
                redirect_index = args.index('>')
                if redirect_index < len(args) - 1:
                    text = ' '.join(args[:redirect_index])
                    filename = args[redirect_index + 1]
                    
                    with open(filename, 'w') as f:
                        f.write(text)
                    return f"Written to {filename}"
            except Exception as e:
                return f"Error writing to file: {str(e)}"
        
        return ' '.join(args)
    
    def cmd_ps(self, args: List[str]) -> str:
        """List running processes."""
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    pinfo = proc.info
                    processes.append(f"{pinfo['pid']:>6} {pinfo['name']:<20} {pinfo['cpu_percent']:>6.1f}% {pinfo['memory_percent']:>6.1f}%")
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
            
            header = f"{'PID':>6} {'NAME':<20} {'CPU%':>6} {'MEM%':>6}"
            return header + '\n' + '\n'.join(processes[:20])  # Show top 20 processes
            
        except Exception as e:
            return f"Error listing processes: {str(e)}"
    
    def cmd_top(self, args: List[str]) -> str:
        """Show system resource usage."""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            return f"""System Resource Usage:
CPU Usage: {cpu_percent}%
Memory Usage: {memory.percent}% ({memory.used // (1024**3)}GB / {memory.total // (1024**3)}GB)
Disk Usage: {disk.percent}% ({disk.used // (1024**3)}GB / {disk.total // (1024**3)}GB)
"""
        except Exception as e:
            return f"Error getting system info: {str(e)}"
    
    def cmd_kill(self, args: List[str]) -> str:
        """Kill a process by PID."""
        if not args:
            return "Error: kill requires a process ID"
        
        try:
            pid = int(args[0])
            os.kill(pid, 9)  # SIGKILL
            return f"Killed process {pid}"
        except ValueError:
            return "Error: Invalid process ID"
        except ProcessLookupError:
            return f"Error: Process {args[0]} not found"
        except PermissionError:
            return f"Error: Permission denied to kill process {args[0]}"
    
    def cmd_clear(self) -> str:
        """Clear the screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
        return ""
    
    def cmd_history(self, args: List[str]) -> str:
        """Show command history."""
        if args and args[0] == 'clear':
            self.command_history = []
            return "Command history cleared"
        
        return '\n'.join([f"{i+1:>4}  {cmd}" for i, cmd in enumerate(self.command_history[-20:])])
    
    def cmd_help(self) -> str:
        """Show help information."""
        return """Available Commands:
  ls [dir]           - List directory contents
  cd [dir]           - Change directory
  pwd                - Print working directory
  mkdir <dir>        - Create directory
  rm <file/dir>      - Remove file or directory
  cp <src> <dst>     - Copy file or directory
  mv <src> <dst>     - Move or rename file or directory
  cat <file>         - Display file contents
  echo <text>        - Echo text
  ps                 - List running processes
  top                - Show system resource usage
  kill <pid>         - Kill process by ID
  clear              - Clear screen
  history            - Show command history
  history clear      - Clear command history
  help               - Show this help
  ai <query>         - AI-powered natural language commands
  monitor            - Show system monitoring dashboard
  find <pattern>     - Find files matching pattern
  grep <pattern> <file> - Search for pattern in file
  chmod <mode> <file> - Change file permissions
  chown <owner> <file> - Change file ownership
  exit/quit          - Exit terminal
"""
    
    def cmd_ai(self, query: str) -> str:
        """AI-powered natural language command processing."""
        if not query:
            return "Error: AI command requires a query"
        
        # Simple natural language processing for common operations
        query_lower = query.lower()
        
        # Create folder and move file
        if 'create' in query_lower and 'folder' in query_lower and 'move' in query_lower:
            return self.process_ai_create_and_move(query)
        
        # List files
        elif 'list' in query_lower and ('files' in query_lower or 'directory' in query_lower):
            return self.execute_command('ls')
        
        # Show current directory
        elif 'where' in query_lower and 'am' in query_lower:
            return self.execute_command('pwd')
        
        # Show system info
        elif 'system' in query_lower and 'info' in query_lower:
            return self.execute_command('top')
        
        # Show processes
        elif 'processes' in query_lower or 'running' in query_lower:
            return self.execute_command('ps')
        
        else:
            return f"AI: I understand you want to '{query}', but I need more specific instructions. Try using standard commands or be more specific with your request."
    
    def process_ai_create_and_move(self, query: str) -> str:
        """Process AI commands for creating folders and moving files."""
        # Extract folder name and file name using regex
        folder_match = re.search(r'folder\s+(\w+)', query)
        file_match = re.search(r'(\w+\.\w+)', query)
        
        if folder_match and file_match:
            folder_name = folder_match.group(1)
            file_name = file_match.group(1)
            
            # Create folder
            mkdir_result = self.execute_command(f'mkdir {folder_name}')
            
            # Move file
            mv_result = self.execute_command(f'mv {file_name} {folder_name}/')
            
            return f"AI: {mkdir_result}\n{mv_result}"
        else:
            return "AI: I couldn't understand the folder and file names. Please be more specific."
    
    def cmd_monitor(self) -> str:
        """Show system monitoring dashboard."""
        try:
            # CPU information
            cpu_count = psutil.cpu_count()
            cpu_percent = psutil.cpu_percent(interval=1, percpu=True)
            cpu_avg = sum(cpu_percent) / len(cpu_percent)
            
            # Memory information
            memory = psutil.virtual_memory()
            swap = psutil.swap_memory()
            
            # Disk information
            disk = psutil.disk_usage('/')
            
            # Network information
            network = psutil.net_io_counters()
            
            # Boot time
            boot_time = datetime.fromtimestamp(psutil.boot_time())
            
            return f"""🖥️  System Monitoring Dashboard
{'='*50}

📊 CPU Information:
  Cores: {cpu_count}
  Usage: {cpu_avg:.1f}% (Average)
  Per Core: {', '.join([f'{x:.1f}%' for x in cpu_percent[:4]])}{'...' if len(cpu_percent) > 4 else ''}

💾 Memory Information:
  Total: {memory.total // (1024**3)} GB
  Used: {memory.used // (1024**3)} GB ({memory.percent:.1f}%)
  Available: {memory.available // (1024**3)} GB
  Swap: {swap.used // (1024**3)} GB / {swap.total // (1024**3)} GB

💿 Disk Information:
  Total: {disk.total // (1024**3)} GB
  Used: {disk.used // (1024**3)} GB ({disk.percent:.1f}%)
  Free: {disk.free // (1024**3)} GB

🌐 Network Information:
  Bytes Sent: {network.bytes_sent // (1024**2)} MB
  Bytes Received: {network.bytes_recv // (1024**2)} MB

⏰ System Uptime: {datetime.now() - boot_time}
"""
        except Exception as e:
            return f"Error getting system monitoring info: {str(e)}"
    
    def cmd_find(self, args: List[str]) -> str:
        """Find files matching pattern."""
        if not args:
            return "Error: find requires a search pattern"
        
        pattern = args[0]
        results = []
        
        try:
            for root, dirs, files in os.walk(self.current_dir):
                for file in files:
                    if pattern.lower() in file.lower():
                        results.append(os.path.join(root, file))
                if len(results) > 50:  # Limit results
                    results.append("... (too many results, showing first 50)")
                    break
        except Exception as e:
            return f"Error searching: {str(e)}"
        
        return '\n'.join(results) if results else f"No files found matching '{pattern}'"
    
    def cmd_grep(self, args: List[str]) -> str:
        """Search for pattern in file."""
        if len(args) < 2:
            return "Error: grep requires pattern and filename"
        
        pattern, filename = args[0], args[1]
        results = []
        
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                for line_num, line in enumerate(f, 1):
                    if pattern.lower() in line.lower():
                        results.append(f"{filename}:{line_num}: {line.strip()}")
        except FileNotFoundError:
            return f"Error: File '{filename}' not found"
        except Exception as e:
            return f"Error searching in file: {str(e)}"
        
        return '\n'.join(results) if results else f"Pattern '{pattern}' not found in '{filename}'"
    
    def cmd_chmod(self, args: List[str]) -> str:
        """Change file permissions."""
        if len(args) < 2:
            return "Error: chmod requires mode and filename"
        
        mode, filename = args[0], args[1]
        try:
            os.chmod(filename, int(mode, 8))
            return f"Changed permissions of '{filename}' to {mode}"
        except FileNotFoundError:
            return f"Error: File '{filename}' not found"
        except Exception as e:
            return f"Error changing permissions: {str(e)}"
    
    def cmd_chown(self, args: List[str]) -> str:
        """Change file ownership."""
        if len(args) < 2:
            return "Error: chown requires owner and filename"
        
        owner, filename = args[0], args[1]
        try:
            shutil.chown(filename, user=owner)
            return f"Changed ownership of '{filename}' to {owner}"
        except FileNotFoundError:
            return f"Error: File '{filename}' not found"
        except Exception as e:
            return f"Error changing ownership: {str(e)}"
    
    def execute_system_command(self, command: str) -> str:
        """Execute system commands using subprocess."""
        try:
            result = subprocess.run(
                command, 
                shell=True, 
                capture_output=True, 
                text=True, 
                cwd=self.current_dir,
                timeout=30
            )
            
            output = result.stdout
            if result.stderr:
                output += f"\nError: {result.stderr}"
            
            return output if output else f"Command executed (exit code: {result.returncode})"
            
        except subprocess.TimeoutExpired:
            return "Error: Command timed out"
        except Exception as e:
            return f"Error executing command: {str(e)}"
    
    def run(self):
        """Main terminal loop."""
        print("🐍 Python Terminal v1.0")
        print("Type 'help' for available commands or 'exit' to quit")
        print("=" * 50)
        
        while True:
            try:
                command = input(self.display_prompt()).strip()
                
                if not command:
                    continue
                
                result = self.execute_command(command)
                
                if result == "exit":
                    self.save_history()
                    print("Goodbye! 👋")
                    break
                
                if result:
                    print(result)
                    
            except KeyboardInterrupt:
                print("\nUse 'exit' to quit the terminal")
            except EOFError:
                print("\nGoodbye! 👋")
                break
            except Exception as e:
                print(f"Unexpected error: {str(e)}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description='Python-Based Command Terminal')
    parser.add_argument('--version', action='version', version='Python Terminal v1.0')
    args = parser.parse_args()
    
    terminal = Terminal()
    terminal.run()


if __name__ == "__main__":
    main()
