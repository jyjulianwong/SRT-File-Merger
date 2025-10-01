# Quick Start Guide

## Installation

Using [uv](https://docs.astral.sh/uv/) (recommended):

```bash
# Install the package (creates virtual environment automatically)
uv sync
```

Or using pip:

```bash
pip install -e .
```

## Basic Usage

### 1. Merge Two Files (No Time Offset)

```bash
# Using uv
uv run srt-merger examples/example1.srt examples/example2.srt -o output.srt

# Or if installed globally
srt-merger examples/example1.srt examples/example2.srt -o output.srt
```

### 2. Merge with Time Offset

```bash
# Add 10 seconds offset to the second file
uv run srt-merger examples/example1.srt examples/example2.srt -o output.srt --offsets 0 10
```

### 3. Merge Multiple Files

```bash
# Merge 3 files with different offsets
uv run srt-merger part1.srt part2.srt part3.srt -o final.srt --offsets 0 900 1800
```

## Running Tests

```bash
# Using uv
uv run pytest -v

# Or if pytest is installed globally
pytest -v
```

## Common Use Cases

### Concatenate Sequential Video Parts

If you have a video split into parts with continuous subtitles:

```bash
uv run srt-merger part1.srt part2.srt part3.srt -o complete.srt
```

### Merge with Video Timing

If your second video starts at 30 minutes (1800 seconds):

```bash
uv run srt-merger movie_part1.srt movie_part2.srt -o full_movie.srt --offsets 0 1800
```

## Tips

- **Time offsets** are in seconds
- The tool automatically renumbers subtitles sequentially
- UTF-8 encoding is used for all files
- Output directory is created automatically if it doesn't exist
- `uv` provides faster dependency resolution and automatic virtual environment management

## Help

```bash
uv run srt-merger --help
```

## Why uv?

[uv](https://docs.astral.sh/uv/) is a fast Python package installer and resolver written in Rust. It's:
- **10-100x faster** than pip
- **Automatic virtual environment management** - no need to manually create/activate venvs
- **Compatible with pip** - uses the same package index (PyPI)
- **Drop-in replacement** for many pip commands

