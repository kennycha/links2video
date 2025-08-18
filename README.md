# Links2Video

Automated tool for merging multiple YouTube links into a single video

## Features

- Extract audio/video from multiple YouTube links
- Prioritize official audio sources from YouTube
- Merge multiple audio files into one
- Generate video with background image
- FastAPI-based REST API

## Quick Start

### 1. Install Dependencies

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install package
pip install -e .
```

### 2. Install External Tools

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

### 3. Run Server

```bash
# Method 1: Direct execution
python run.py

# Method 2: Use installed CLI command (future support)
# links2video
```

Server runs at http://localhost:8000.

## API Usage

### POST /process

Process YouTube links to generate a single video.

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
  "output_video": "output_20250817_123456.mp4",
  "tracks": ["IU - Love wins all", "NewJeans - Super Shy"],
  "message": "Video generated successfully. File size: 15.2MB"
}
```

### GET /health

Check API server status.

## Priority Official Audio Download

When `prefer_official: true` is set:

- **Priority Official Channels**: VEVO, 1theK, Stone Music, SMTOWN, etc.
- **Official Keywords**: "official", "official audio", "official MV"
- **Score-based Selection**: Automatically select the most reliable audio source

## Project Structure

```
links2video/
├── src/
│   └── links2video/
│       ├── __init__.py          # Package initialization
│       ├── main.py              # FastAPI application
│       ├── url_parser.py        # YouTube URL parsing and processing
│       ├── youtube_downloader.py # YouTube audio download
│       └── video_generator.py   # Video generation and audio merging
├── run.py               # Execution script
├── pyproject.toml       # Project configuration and dependencies
├── spec.md              # Technical specification
└── CLAUDE.md            # Claude Code guide
```

## Development

API documentation is available at http://localhost:8000/docs after running the server.

## Important Notes

- Use YouTube downloads in compliance with copyright laws
- Recommended for personal use only
- Processing large playlists may take considerable time
