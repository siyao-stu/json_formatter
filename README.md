# JSON Formatter Tool

A powerful JSON formatting tool that provides both command-line and graphical interface for quickly formatting JSON data into structured, indented, and aligned format for easy reading.

## Features

### Command Line Version
- Format JSON strings into readable structures
- Support command line input
- Automatically detect and fix common JSON format errors
- Support reading JSON data from files
- Interactive mode

### Graphical Interface Version
- Intuitive GUI interface, easy to use
- Real-time formatting preview
- Support import and export from files
- Adjustable indent size
- Support copy to clipboard
- Status bar showing operation results

## Usage

### Command Line Version

#### Direct Formatting
```bash
python json_formatter.py '{"name":"John","age":30,"city":"New York"}'
```

#### Read from File
```bash
python json_formatter.py -f input.json
```

#### Interactive Mode
```bash
python json_formatter.py -i
```

### Graphical Interface Version

#### Run GUI Application
```bash
python gui_app.py
```

#### Feature Description
1. **Input Area**: Input JSON data to be formatted
2. **Format Button**: Click to format JSON and display results in output area
3. **File Operations**: Support importing JSON from files and saving formatted results
4. **Settings Options**: Adjust indent size and ASCII output options
5. **Copy Function**: One-click copy formatted results to clipboard

## Windows Executable Packaging

### Packaging Steps (Windows Only)
1. Copy the entire `json_formatter` folder to a Windows computer
2. Ensure Python 3.6+ and pip are installed on the Windows machine
3. Run the build script:
   ```cmd
   build.bat
   ```
4. After packaging, the executable file will be created at `dist\JSONFormatter.exe`

### Packaging Requirements
- Windows operating system
- Python 3.6+
- PyInstaller (automatically installed by the build script)

### Using the Packaged Program
Double-click `JSONFormatter.exe` to open the graphical interface application without installing Python environment.

## Project Structure
```
json_formatter/
├── README.md              # Project documentation
├── json_formatter.py      # Command line version
├── gui_app.py            # Graphical interface version
├── setup.py              # macOS packaging configuration
├── build.bat             # Windows packaging script
└── example.json          # Example JSON file
```

**Note**: The `build/` and `dist/` directories are created during the packaging process and can be safely deleted after use.

## Technical Support
If you encounter issues, please check:
1. Whether Python environment is correctly installed
2. Whether JSON format is correct
3. Whether file paths are valid

## Cross-Platform Support

### Running from Source
All platforms can run the application directly from source:
```bash
python gui_app.py
```

### Creating Executables
- **Windows**: Use `build.bat` on Windows to create `.exe` file
- **macOS**: Use `python setup.py py2app` (requires macOS environment)
- **Linux**: Use PyInstaller on Linux to create Linux executable

### Quick Start for Windows Users
1. Download the project files
2. On a Windows machine, double-click `build.bat`
3. Wait for the build process to complete
4. Find `JSONFormatter.exe` in the `dist` folder
5. Double-click to run the application

**Note**: The project has been cleaned and no pre-built executables are included. You must build the executable on the target platform.

