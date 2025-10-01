# SRT File Merger

A simple and efficient command-line tool for merging multiple SRT (SubRip) subtitle files into a single file.

## Features

- ✅ Merge 2 or more SRT files into one
- ✅ Automatic subtitle renumbering
- ✅ Optional time offset support for each file
- ✅ Proper timestamp parsing and formatting
- ✅ UTF-8 encoding support
- ✅ Comprehensive error handling
- ✅ Cross-platform compatibility

## Installation

### From Source (Recommended)

Using [uv](https://docs.astral.sh/uv/) (recommended for faster dependency resolution):

```bash
# Clone the repository
git clone https://github.com/jyjulianwong/SRT-File-Merger.git
cd SRT-File-Merger

# Install dependencies and create virtual environment
uv sync
```

Or using pip:

```bash
# Clone the repository
git clone https://github.com/jyjulianwong/SRT-File-Merger.git
cd SRT-File-Merger

# Install in development mode
pip install -e .
```

### Using pip (when published)

```bash
pip install srt-file-merger
```

## Usage

### Basic Usage

Merge two or more SRT files without time adjustments:

```bash
# Using uv
uv run srt-merger input1.srt input2.srt -o output.srt

# Or if installed globally
srt-merger input1.srt input2.srt -o output.srt
```

### With Time Offsets

Apply time offsets (in seconds) to each input file:

```bash
# Add 1800 seconds (30 minutes) to the second file
uv run srt-merger input1.srt input2.srt -o output.srt --offsets 0 1800
```

### Multiple Files

Merge three or more files with different offsets:

```bash
uv run srt-merger part1.srt part2.srt part3.srt -o final.srt --offsets 0 900 1800
```

### Python Module

You can also use it as a Python module:

```python
from pathlib import Path
from srt_file_merger import merge_srt_files

input_files = [
    Path("part1.srt"),
    Path("part2.srt"),
]
output_file = Path("merged.srt")
offsets = [0.0, 1800.0]  # Optional

merge_srt_files(input_files, output_file, offsets)
```

## Command-Line Options

```
usage: srt-merger [-h] -o OUTPUT [--offsets OFFSETS [OFFSETS ...]] [-v]
                  input_files [input_files ...]

Merge multiple SRT subtitle files into one

positional arguments:
  input_files           Input SRT files to merge (minimum 2 files)

options:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output file path
  --offsets OFFSETS [OFFSETS ...]
                        Time offsets in seconds for each input file (optional)
  -v, --version         show program's version number and exit
```

## Development

### Setup Development Environment

```bash
# Using uv (recommended)
uv sync

# Install pre-commit hooks
uv run pre-commit install
```

Or using pip:

```bash
# Install development dependencies
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

### Running Tests

```bash
# Using uv
uv run pytest

# Run with coverage
uv run pytest --cov=srt_file_merger --cov-report=html

# Run specific test file
uv run pytest tests/test_merger.py
```

Or using pytest directly if installed globally:

```bash
pytest
pytest --cov=srt_file_merger --cov-report=html
pytest tests/test_merger.py
```

### Code Quality

```bash
# Using uv
uv run ruff check src/ tests/
uv run ruff format src/ tests/
uv run pyrefly src/
```

Or directly if installed globally:

```bash
ruff check src/ tests/
ruff format src/ tests/
pyrefly src/
```

## Project Structure

```
SRT-File-Merger/
├── src/
│   └── srt_file_merger/
│       ├── __init__.py      # Package initialization
│       ├── __main__.py      # Entry point for python -m
│       ├── cli.py           # Command-line interface
│       └── merger.py        # Core merging logic
├── tests/
│   ├── __init__.py
│   ├── test_cli.py          # CLI tests
│   └── test_merger.py       # Core logic tests
├── pyproject.toml           # Project configuration
├── setup.py                 # Setup script
├── README.md                # This file
└── LICENSE                  # MIT License
```

## SRT File Format

This tool works with standard SRT subtitle files. Each subtitle entry follows this format:

```
1
00:00:01,000 --> 00:00:03,000
First subtitle text

2
00:00:05,000 --> 00:00:07,000
Second subtitle text
```

## Requirements

- Python 3.10 or higher
- No external dependencies (uses only Python standard library)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

**Julian Wong** - [julianwong2000@gmail.com](mailto:julianwong2000@gmail.com)

## Changelog

### Version 0.1.0 (2025-10-01)

- Initial release
- Basic SRT file merging functionality
- Time offset support
- Command-line interface
- Comprehensive test coverage

