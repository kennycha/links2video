# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **YouTube Links to Video Merger** that combines multiple YouTube videos into a single video. The application:

1. Takes multiple YouTube video URLs
2. Downloads audio/video content from each URL using yt-dlp
3. Merges all audio files into a single track using FFmpeg
4. Creates a video file combining the merged audio with a background image
5. Outputs a final `.mp4` file

## Architecture

The project is designed as a **FastAPI-based backend service** with the following core workflow:

- **API Layer**: FastAPI with uvicorn server
- **Audio Processing**: yt-dlp for YouTube downloads, FFmpeg for audio/video manipulation
- **Data Flow**: YouTube URLs → Content download → Audio merging → Video generation

### Key Functions
- `extract_urls_from_text(text_path)`: Extract YouTube URLs from text file
- `download_audio_from_urls(urls, output_dir)`: Download audio from YouTube URLs using yt-dlp
- `merge_audio_files(audio_files, output_path)`: Merge multiple audio files with FFmpeg
- `create_video_with_playlist(audio_files, output_video)`: Generate complete video from audio files

## Development Commands

The project uses a standard Python package structure:
- Python 3.9+ (specified in pyproject.toml)
- Package installation: `pip install -e .`
- Server execution: `python run.py`
- Package import: `from src.links2video import ...`

## API Specification

### POST /process
Processes YouTube URLs and generates video output:

**Request:**
```json
{
  "urls": [
    "https://www.youtube.com/watch?v=abc123",
    "https://www.youtube.com/watch?v=def456"
  ],
  "prefer_official": true
}
```

**Response:**
```json
{
  "status": "success",
  "output_video": "output_timestamp.mp4", 
  "tracks": ["URL 1", "URL 2", ...],
  "message": "Video generated successfully. File size: X.XMB"
}
```

## CLI Mode Support

The application also supports CLI mode for processing text files containing YouTube URLs:

```bash
python run.py cli <text_filename>
```

- Input files should be placed in `inputs/` directory
- Output videos will be saved in `outputs/` directory
- Text file should contain one YouTube URL per line

## Dependencies & External Tools

The project relies on external command-line tools:
- **FFmpeg**: For audio merging and video generation
- **yt-dlp**: For YouTube audio downloads

## File Structure

Standard Python package layout:
```
links2video/
├── src/
│   └── links2video/
│       ├── __init__.py          # Package initialization
│       ├── main.py              # FastAPI application
│       ├── url_parser.py        # YouTube URL parsing from text files
│       ├── url_downloader.py    # YouTube audio download
│       └── video_generator.py   # Video generation and audio merging
├── run.py               # Execution script
├── pyproject.toml       # Project configuration and dependencies
├── spec.md              # Technical specification
├── CLAUDE.md            # Claude Code guidance
├── downloads/           # Downloaded MP3 files directory (gitignored)
├── output_*.mp4         # Generated video outputs (gitignored)
└── background.jpg       # Auto-generated background image (gitignored)
```