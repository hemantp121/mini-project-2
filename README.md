# Simple Browser

A lightweight desktop web browser built with Python, PyQt5, and Qt WebEngine.

## Features

- Tabbed browsing
- Address bar with HTTPS URL handling
- Back, forward, home, and new-tab controls
- Closable tabs
- Right-click option to open links in a new tab
- Download save dialog with progress printed to the console
- Dark-themed interface

## Requirements

- Python 3.8 or later
- `PyQt5`
- `PyQtWebEngine`

## Run locally

1. Install the dependencies:

   ```bash
   pip install PyQt5 PyQtWebEngine
   ```

2. Start the application:

   ```bash
   python Browser/Browser.py
   ```

The browser opens with Google as its home page.

## Project structure

```
Browser/
  Browser.py       # Application source code
  Browser.spec     # PyInstaller build configuration
  icon.ico         # Application icon
ppt and report/    # Project presentation, report, and flowchart
```

## Build an executable

The project includes a PyInstaller specification file. After installing PyInstaller, run the following from the `Browser` directory:

```bash
pip install pyinstaller
pyinstaller Browser.spec
```

Build output is created by PyInstaller in its configured output directories.
