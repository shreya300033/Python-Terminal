# Python-Based Command Terminal

A fully functioning terminal with Python backend supporting file operations, directory navigation, process checks, and AI-powered natural language queries.

## Features

### Mandatory Features ✅
- **File and Directory Commands**: `ls`, `cd`, `pwd`, `mkdir`, `rm`, `cp`, `mv`, `cat`
- **Proper Error Handling**: Comprehensive error handling for invalid commands and file operations
- **Clean and Responsive Interface**: Modern CLI interface with colored output and intuitive prompts

### Optional Add-ons ✅
- **AI-Powered Terminal**: Natural language queries (e.g., "create a folder test and move file1.txt into it")
- **Command History and Auto-completion**: Full command history with tab completion
- **System Monitoring**: CPU and memory monitoring tools with real-time dashboard

## Installation

1. Clone or download the project files
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage
```bash
python terminal.py
```

### Command Line Options
```bash
python terminal.py --help
python terminal.py --version
```

## Available Commands

### File and Directory Operations
- `ls [dir]` - List directory contents with file sizes and types
- `cd [dir]` - Change directory (defaults to home directory)
- `pwd` - Print current working directory
- `mkdir <dir>` - Create directory
- `rm <file/dir>` - Remove file or directory
- `cp <src> <dst>` - Copy file or directory
- `mv <src> <dst>` - Move or rename file or directory
- `cat <file>` - Display file contents
- `echo <text>` - Echo text

### System Operations
- `ps` - List running processes with CPU and memory usage
- `top` - Show system resource usage (CPU, memory, disk)
- `kill <pid>` - Kill process by ID
- `monitor` - Show comprehensive system monitoring dashboard

### Utility Commands
- `clear` - Clear screen
- `history` - Show command history (last 20 commands)
- `history clear` - Clear command history
- `help` - Show help information
- `find <pattern>` - Find files matching pattern
- `grep <pattern> <file>` - Search for pattern in file
- `chmod <mode> <file>` - Change file permissions
- `chown <owner> <file>` - Change file ownership

### AI-Powered Commands
- `ai <query>` - Natural language command processing
  - Examples:
    - `ai create a folder test and move file1.txt into it`
    - `ai list files in current directory`
    - `ai show system information`
    - `ai where am I`

### Exit Commands
- `exit` or `quit` - Exit the terminal

## Features in Detail

### Command History and Auto-completion
- **History**: Commands are automatically saved to `~/.python_terminal_history`
- **Auto-completion**: Press `Tab` to auto-complete commands and file paths
- **History Navigation**: Use arrow keys to navigate through command history

### AI-Powered Natural Language Processing
The terminal includes basic AI capabilities for natural language queries:
- Understands common phrases like "create folder", "move file", "list files"
- Processes complex requests like "create a folder test and move file1.txt into it"
- Provides helpful suggestions when commands are unclear

### System Monitoring
- **Real-time CPU usage** with per-core breakdown
- **Memory usage** including swap information
- **Disk usage** statistics
- **Network I/O** counters
- **System uptime** information
- **Process monitoring** with resource usage

### Error Handling
- Comprehensive error messages for file operations
- Permission error handling
- File not found error handling
- Invalid command suggestions
- Timeout protection for system commands

## Examples

### Basic File Operations
```bash
$ ls
📁 Documents/
📄 file1.txt (1024 bytes)
📄 script.py (2048 bytes)

$ mkdir test_folder
Created directory: test_folder

$ cp file1.txt test_folder/
Copied file 'file1.txt' to 'test_folder/'

$ rm file1.txt
Removed file: file1.txt
```

### AI-Powered Commands
```bash
$ ai create a folder backup and move all txt files into it
AI: Created directory: backup
Moved 'file1.txt' to 'backup/'
Moved 'file2.txt' to 'backup/'

$ ai show me system information
System Resource Usage:
CPU Usage: 15.2%
Memory Usage: 45.8% (7GB / 16GB)
Disk Usage: 23.4% (234GB / 1000GB)
```

### System Monitoring
```bash
$ monitor
🖥️  System Monitoring Dashboard
==================================================

📊 CPU Information:
  Cores: 8
  Usage: 12.5% (Average)
  Per Core: 15.2%, 8.1%, 12.3%, 14.7%...

💾 Memory Information:
  Total: 16 GB
  Used: 7 GB (45.8%)
  Available: 9 GB
  Swap: 0 GB / 8 GB

💿 Disk Information:
  Total: 1000 GB
  Used: 234 GB (23.4%)
  Free: 766 GB
```

## Technical Details

### Dependencies
- **psutil**: System and process monitoring
- **readline**: Command history and auto-completion (built-in)
- **subprocess**: System command execution
- **pathlib**: Modern path handling
- **platform**: System information

### File Structure
```
python-cmd/
├── terminal.py          # Main terminal application
├── requirements.txt     # Python dependencies
└── README.md           # This documentation
```

### Cross-Platform Support
- **Windows**: Full support with Windows-specific optimizations
- **Linux**: Full support with Unix-style commands
- **macOS**: Full support with macOS-specific features

## Advanced Usage

### Customizing the Terminal
The terminal can be customized by modifying the `Terminal` class:
- Change prompt format in `display_prompt()`
- Add new commands in `execute_command()`
- Modify AI processing in `cmd_ai()`

### Extending Functionality
To add new commands:
1. Add command name to the `completer()` function
2. Create a new `cmd_<name>()` method
3. Add the command to the `execute_command()` method
4. Update the help text in `cmd_help()`

## Troubleshooting

### Common Issues
1. **Permission Errors**: Ensure you have proper permissions for file operations
2. **Command Not Found**: Use `help` to see available commands
3. **History Not Saving**: Check write permissions in home directory

### Performance Notes
- Command history is limited to 100 commands to prevent memory issues
- System monitoring uses 1-second intervals for CPU measurement
- File search is limited to 50 results to prevent overwhelming output

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the terminal functionality.
