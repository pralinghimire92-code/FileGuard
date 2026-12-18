# FileGuard

A simple command-line file integrity monitor. It records a fingerprint (SHA-256 hash) of every file in a folder, then tells you later if any file was modified, added, or deleted.

Use it only on folders and files you own.

## Features

- Detects modified, added, and deleted files
- Uses SHA-256 hashing, so even a one-character change is caught
- Reads large files in chunks to keep memory use low
- Skips files it cannot read instead of crashing
- No external dependencies, uses only the Python standard library

## Requirements

- Python 3.8 or newer
- No third-party packages (see `requirements.txt`)

## Installation

### 1. Check that Python is installed

```bash
python --version
```

On macOS or Linux you may need `python3` instead:

```bash
python3 --version
```

If Python is missing, download it from https://www.python.org/downloads/

### 2. Get the project

If it is in a Git repository:

```bash
git clone https://github.com/<your-username>/fileguard.git
cd fileguard
```

Or just place `file_guard.py` in a folder and open a terminal there.

### 3. (Optional) Create a virtual environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install requirements

```bash
pip install -r requirements.txt
```

This project has no third-party dependencies, so this step installs nothing, but it is safe to run.

## Usage

**Step 1: record the current state of a folder**

```bash
python file_guard.py baseline my_folder
```

**Step 2: check for changes later**

```bash
python file_guard.py check my_folder
```

Example output:

```
[MODIFIED] my_folder/notes.txt
[ADDED] my_folder/new_file.txt
[DELETED] my_folder/old_file.txt

Summary: 1 modified, 1 added, 1 deleted
```

If nothing changed:

```
All good: no changes detected.
```

The baseline is saved in `baseline.json` in the folder where you run the command. Keep it somewhere safe, since anyone who can edit it could hide changes.

## Try it safely

```bash
mkdir test_folder
echo "hello" > test_folder/a.txt
python file_guard.py baseline test_folder
echo "changed" >> test_folder/a.txt
python file_guard.py check test_folder
```

## Ideas for improvement

- Run the check automatically every few minutes
- Send an email or desktop alert when something changes
- Add an ignore list for files that change often, like logs
- Store the baseline with a signature so it cannot be tampered with

## Disclaimer

FileGuard is a learning project and not a replacement for professional security software.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
