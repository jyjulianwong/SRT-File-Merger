"""Tests for the SRT merger module."""

from pathlib import Path

import pytest

from srt_file_merger.merger import (
    adjust_timestamps,
    format_timestamp,
    merge_srt_files,
    parse_timestamp,
    renumber_subtitles,
)


def test_parse_timestamp():
    """Test timestamp parsing."""
    assert parse_timestamp("00:00:10,500") == 10.5
    assert parse_timestamp("00:01:00,000") == 60.0
    assert parse_timestamp("01:30:45,250") == 5445.25


def test_format_timestamp():
    """Test timestamp formatting."""
    assert format_timestamp(10.5) == "00:00:10,500"
    assert format_timestamp(60.0) == "00:01:00,000"
    assert format_timestamp(5445.25) == "01:30:45,250"


def test_format_timestamp_negative():
    """Test that negative timestamps are clamped to zero."""
    assert format_timestamp(-10) == "00:00:00,000"


def test_adjust_timestamps():
    """Test timestamp adjustment."""
    srt_content = """1
00:00:01,000 --> 00:00:03,000
First subtitle

2
00:00:05,000 --> 00:00:07,000
Second subtitle
"""

    adjusted = adjust_timestamps(srt_content, 10.0)
    assert "00:00:11,000 --> 00:00:13,000" in adjusted
    assert "00:00:15,000 --> 00:00:17,000" in adjusted


def test_renumber_subtitles():
    """Test subtitle renumbering."""
    srt_content = """1
00:00:01,000 --> 00:00:03,000
First subtitle

5
00:00:05,000 --> 00:00:07,000
Second subtitle
"""

    renumbered = renumber_subtitles(srt_content, start_index=10)
    lines = renumbered.split("\n")

    # Find the index lines
    indices = [line for line in lines if line.strip().isdigit()]
    assert indices[0] == "10"
    assert indices[1] == "11"


def test_merge_srt_files_basic(tmp_path):
    """Test basic SRT file merging."""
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

    merge_srt_files([file1, file2], output)

    # Check output exists and contains both subtitles
    assert output.exists()
    content = output.read_text()
    assert "First subtitle" in content
    assert "Second subtitle" in content

    # Check renumbering
    lines = content.split("\n")
    indices = [line for line in lines if line.strip().isdigit()]
    assert len(indices) == 2
    assert indices[0] == "1"
    assert indices[1] == "2"


def test_merge_srt_files_with_offsets(tmp_path):
    """Test SRT file merging with time offsets."""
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

    # Apply 10 second offset to second file
    merge_srt_files([file1, file2], output, offsets=[0.0, 10.0])

    content = output.read_text()

    # First file should remain at 00:00:01
    assert "00:00:01,000 --> 00:00:03,000" in content

    # Second file should be offset by 10 seconds
    assert "00:00:11,000 --> 00:00:13,000" in content


def test_merge_srt_files_validation_errors():
    """Test error handling in merge function."""
    # Test with no input files
    with pytest.raises(ValueError, match="At least one input file"):
        merge_srt_files([], Path("output.srt"))

    # Test with single file
    with pytest.raises(ValueError, match="At least two input files"):
        merge_srt_files([Path("test.srt")], Path("output.srt"))

    # Test with mismatched offsets
    with pytest.raises(ValueError, match="Number of offsets"):
        merge_srt_files(
            [Path("test1.srt"), Path("test2.srt")],
            Path("output.srt"),
            offsets=[0.0],
        )


def test_merge_srt_files_file_not_found():
    """Test handling of non-existent files."""
    with pytest.raises(FileNotFoundError):
        merge_srt_files(
            [Path("nonexistent1.srt"), Path("nonexistent2.srt")],
            Path("output.srt"),
        )


def test_merge_srt_files_creates_directory(tmp_path):
    """Test that output directory is created if it doesn't exist."""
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

    # Output to nested directory that doesn't exist
    output = tmp_path / "subdir" / "nested" / "output.srt"

    merge_srt_files([file1, file2], output)

    assert output.exists()
