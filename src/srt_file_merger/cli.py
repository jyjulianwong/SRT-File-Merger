"""Command-line interface for SRT File Merger."""

import argparse
import sys
from pathlib import Path
from typing import List

from srt_file_merger import __version__
from srt_file_merger.merger import merge_srt_files


def parse_arguments(args: List[str] | None = None) -> argparse.Namespace:
    """Parse command-line arguments.

    Args:
        args: List of arguments (defaults to sys.argv)

    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        prog="srt-merger",
        description="Merge multiple SRT subtitle files into one",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Merge two files without time offset
  srt-merger input1.srt input2.srt -o output.srt
  
  # Merge with time offsets (in seconds)
  srt-merger input1.srt input2.srt -o output.srt --offsets 0 1800
  
  # Merge three files with different offsets
  srt-merger part1.srt part2.srt part3.srt -o final.srt --offsets 0 900 1800
        """,
    )

    parser.add_argument(
        "input_files",
        type=Path,
        nargs="+",
        help="Input SRT files to merge (minimum 2 files)",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        required=True,
        help="Output file path",
    )

    parser.add_argument(
        "--offsets",
        type=float,
        nargs="+",
        default=None,
        help="Time offsets in seconds for each input file (optional)",
    )

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    return parser.parse_args(args)


def main() -> int:
    """Main entry point for CLI.

    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        args = parse_arguments()

        # Validate input
        if len(args.input_files) < 2:
            print("Error: At least 2 input files are required", file=sys.stderr)
            return 1

        # Check if input files exist
        for input_file in args.input_files:
            if not input_file.exists():
                print(f"Error: File not found: {input_file}", file=sys.stderr)
                return 1

        # Validate offsets if provided
        if args.offsets is not None:
            if len(args.offsets) != len(args.input_files):
                print(
                    f"Error: Number of offsets ({len(args.offsets)}) must match "
                    f"number of input files ({len(args.input_files)})",
                    file=sys.stderr,
                )
                return 1

        # Perform merge
        print(f"Merging {len(args.input_files)} files...")
        merge_srt_files(
            input_files=args.input_files,
            output_file=args.output,
            offsets=args.offsets,
        )

        print(f"✓ Successfully created: {args.output}")
        return 0

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
