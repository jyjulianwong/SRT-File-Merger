"""Core SRT file merging functionality."""

import re
from pathlib import Path
from typing import List


def parse_timestamp(timestamp: str) -> float:
    """Parse SRT timestamp to seconds.

    Args:
        timestamp: Timestamp in format HH:MM:SS,mmm

    Returns:
        Total seconds as float
    """
    time_part, milliseconds = timestamp.split(",")
    hours, minutes, seconds = map(int, time_part.split(":"))
    total_seconds = hours * 3600 + minutes * 60 + seconds + int(milliseconds) / 1000
    return total_seconds


def format_timestamp(seconds: float) -> str:
    """Format seconds to SRT timestamp format.

    Args:
        seconds: Total seconds as float

    Returns:
        Formatted timestamp in HH:MM:SS,mmm format
    """
    if seconds < 0:
        seconds = 0

    hours = int(seconds // 3600)
    seconds %= 3600
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    milliseconds = int((seconds % 1) * 1000)

    return f"{hours:02d}:{minutes:02d}:{secs:02d},{milliseconds:03d}"


def adjust_timestamps(srt_content: str, offset: float) -> str:
    """Adjust all timestamps in SRT content by given offset.

    Args:
        srt_content: Raw SRT file content
        offset: Offset in seconds to add to all timestamps

    Returns:
        SRT content with adjusted timestamps
    """
    timestamp_pattern = r"(\d{2}:\d{2}:\d{2},\d{3})"

    def replace_timestamp(match):
        timestamp = match.group(1)
        seconds = parse_timestamp(timestamp)
        new_seconds = seconds + offset
        return format_timestamp(new_seconds)

    return re.sub(timestamp_pattern, replace_timestamp, srt_content)


def renumber_subtitles(srt_content: str, start_index: int = 1) -> str:
    """Renumber subtitle indices sequentially.

    Args:
        srt_content: Raw SRT file content
        start_index: Starting index for numbering

    Returns:
        SRT content with renumbered indices
    """
    lines = srt_content.strip().split("\n")
    result = []
    current_index = start_index

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # Check if this is an index line (should be a number)
        if line.isdigit():
            result.append(str(current_index))  # pyrefly: ignore
            current_index += 1
        else:
            result.append(lines[i])  # pyrefly: ignore

        i += 1

    return "\n".join(result)


def read_srt_file(file_path: Path) -> str:
    """Read SRT file with proper encoding handling.

    Args:
        file_path: Path to SRT file

    Returns:
        File content as string

    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If file is empty or invalid
    """
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    content = file_path.read_text(encoding="utf-8")

    if not content.strip():
        raise ValueError(f"File is empty: {file_path}")

    return content


def merge_srt_files(
    input_files: List[Path],
    output_file: Path,
    offsets: List[float] | None = None,
) -> None:
    """Merge multiple SRT files into a single file.

    Args:
        input_files: List of input SRT file paths
        output_file: Output file path
        offsets: Optional list of time offsets (in seconds) for each file.
                If None, files are concatenated without time adjustment.

    Raises:
        ValueError: If input validation fails
        FileNotFoundError: If any input file doesn't exist
    """
    if not input_files:
        raise ValueError("At least one input file is required")

    if len(input_files) < 2:
        raise ValueError("At least two input files are required for merging")

    if offsets is not None and len(offsets) != len(input_files):
        raise ValueError(
            f"Number of offsets ({len(offsets)}) must match "
            f"number of input files ({len(input_files)})"
        )

    # Default offsets to 0 if not provided
    if offsets is None:
        offsets = [0.0] * len(input_files)

    merged_content = []
    current_subtitle_index = 1

    for i, (file_path, offset) in enumerate(zip(input_files, offsets)):
        # Read and validate file
        content = read_srt_file(file_path)

        # Adjust timestamps if offset is provided
        if offset != 0:
            content = adjust_timestamps(content, offset)

        # Renumber subtitles to continue from previous file
        content = renumber_subtitles(content, start_index=current_subtitle_index)

        # Count subtitles to update index for next file
        subtitle_count = len(re.findall(r"^\d+$", content, re.MULTILINE))
        current_subtitle_index += subtitle_count

        merged_content.append(content.strip())  # pyrefly: ignore

    # Combine all content with proper spacing
    final_content = "\n\n".join(merged_content)

    # Ensure output directory exists
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Write output file
    output_file.write_text(final_content + "\n", encoding="utf-8")
