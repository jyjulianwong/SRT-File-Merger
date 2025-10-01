"""Tests for the CLI module."""

from pathlib import Path

import pytest

from srt_file_merger.cli import main, parse_arguments


def test_parse_arguments_basic():
    """Test basic argument parsing."""
    args = parse_arguments(["input1.srt", "input2.srt", "-o", "output.srt"])

    assert len(args.input_files) == 2
    assert args.input_files[0] == Path("input1.srt")
    assert args.input_files[1] == Path("input2.srt")
    assert args.output == Path("output.srt")
    assert args.offsets is None


def test_parse_arguments_with_offsets():
    """Test argument parsing with offsets."""
    args = parse_arguments(
        [
            "input1.srt",
            "input2.srt",
            "-o",
            "output.srt",
            "--offsets",
            "0",
            "1800",
        ]
    )

    assert args.offsets == [0.0, 1800.0]


def test_parse_arguments_missing_output():
    """Test that missing output argument raises error."""
    with pytest.raises(SystemExit):
        parse_arguments(["input1.srt", "input2.srt"])


def test_main_success(tmp_path):
    """Test successful CLI execution."""
    # Create test files
    file1 = tmp_path / "test1.srt"
    file1.write_text("""1
00:00:01,000 --> 00:00:03,000
First subtitle
""")

    file2 = tmp_path / "test2.srt"
    file2.write_text("""1
00:00:01,000 --> 00:00:03,000
Second subtitle
""")

    output = tmp_path / "output.srt"

    # Mock sys.argv
    import sys

    old_argv = sys.argv
    try:
        sys.argv = ["srt-merger", str(file1), str(file2), "-o", str(output)]
        exit_code = main()
    finally:
        sys.argv = old_argv

    assert exit_code == 0
    assert output.exists()


def test_main_file_not_found(tmp_path):
    """Test CLI with non-existent file."""
    output = tmp_path / "output.srt"

    import sys

    old_argv = sys.argv
    try:
        sys.argv = [
            "srt-merger",
            "nonexistent1.srt",
            "nonexistent2.srt",
            "-o",
            str(output),
        ]
        exit_code = main()
    finally:
        sys.argv = old_argv

    assert exit_code == 1


def test_main_insufficient_files(tmp_path):
    """Test CLI with only one input file."""
    file1 = tmp_path / "test1.srt"
    file1.write_text("dummy content")
    output = tmp_path / "output.srt"

    import sys

    old_argv = sys.argv
    try:
        sys.argv = ["srt-merger", str(file1), "-o", str(output)]
        exit_code = main()
    finally:
        sys.argv = old_argv

    assert exit_code == 1
