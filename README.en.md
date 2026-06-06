# Port Killer Tool

A modern Windows desktop application for managing network ports and processes. Built with Python and CustomTkinter, it provides an intuitive GUI to query, view, and terminate processes occupying specific ports, making it ideal for development environments where ports need to be frequently freed.

## Features

- **Port Query**: Quickly check port occupancy, displaying process PID, name, and path
- **Port Release**: Forcefully terminate processes occupying a specified port
- **Batch Processing**: Support releasing multiple ports simultaneously (comma-separated)
- **Java Service Scan**: One-click scan of all running Java/Spring Boot services
- **Batch Terminate Java Processes**: Terminate all Java processes at once
- **Real-time Logging**: Display detailed log information during operations
- **Auto-refresh**: Support scheduled automatic refresh of port status
- **Double-click to Terminate**: Double-click any row in the table to terminate the corresponding process

## Technology Stack

- Python 3.8+
- CustomTkinter (modern UI framework)
- PyInstaller (packaged into EXE)

## Project Structure

```
port-killer/
├── main.py              # Application entry point
├── run.py               # Run script
├── requirements.txt     # Dependency configuration
├── ui/                  # UI components
│   ├── app.py           # Main window
│   ├── table_view.py    # Table view
│   └── log_panel.py     # Log panel
├── service/             # Business logic
│   ├── port_service.py     # Port service
│   ├── process_service.py  # Process service
│   └── logger_service.py   # Log service
├── model/               # Data models
│   └── port_info.py     # Port information data class
├── utils/               # Utility functions
│   ├── cmd_utils.py     # Command execution
│   ├── process_utils.py # Process utilities
│   └── time_utils.py    # Time formatting
└── docs/                # Documentation
    └── OPTIMIZATION_PLAN.md
```

## Installation and Running

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python main.py
```

Or run directly:

```bash
python run.py
```

## Usage Instructions

### Basic Operations

1. **Release a Single Port**: Enter the port number (e.g., 8080) in the input field and click "Release Port"
2. **Release Multiple Ports**: Enter multiple ports separated by commas (e.g., 8080,8090,3000)
3. **Check Port Status**: Enter a port number and click "Query Status"
4. **Scan Java Services**: Click the "Scan Java Services" button to view all running Java processes
5. **Terminate All Java Processes**: Click the "Terminate All Java" button

### Log Output Example

```
[INFO] Querying port 8080...
[SUCCESS] Port 8080 released! PID: 12345
[INFO] Operation completed. Released 1 port.
```

## Packaging as EXE

### Method 1: One-Click Packaging (Recommended)

```bash
pyinstaller --onefile --windowed --name "Port Killer Tool" --icon=icon.ico main.py
```

The generated EXE will be at `dist\Port Killer Tool.exe`.

> **Note**: `icon.ico` must be a genuine ICO format file — not a renamed PNG/JPG — otherwise the icon won't apply.

### Method 2: Using build.bat

Double-click the `build.bat` file to automatically package the application (includes virtual environment creation, dependency installation, and the full packaging workflow).

The generated EXE file will be located in the `dist/` directory.

## Frequently Asked Questions

**Q: Why do I get a "Permission Denied" error when running?**

A: Run the program as an administrator. Right-click the EXE or Python executable in Windows and select "Run as administrator".

**Q: Why doesn't the packaged EXE run?**

A: Try repackaging with the `--debug` flag to view error details, or use a virtual environment to ensure clean dependencies.

**Q: Why is the packaged EXE so large?**

A: This is normal behavior for PyInstaller. You can reduce size using UPX compression or switch to cx_Freeze for a smaller footprint.

## Code Characteristics

- **Modular Design**: Clear layered architecture for easy maintenance and extension
- **Engineering Standards**: Full type annotations and docstrings
- **Beautiful GUI**: Modern interface implemented with CustomTkinter
- **Cross-Version Compatibility**: Compatible with Python 3.8+

## System Requirements

- Windows 7 or later
- Python 3.8+ (if not packaged as EXE)
- Administrator privileges (required to terminate processes)

## License

MIT License

## Author

aihei007