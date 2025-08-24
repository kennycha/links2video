# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **YouTube Links to Video Merger** that combines multiple YouTube videos into a single video. The application:

1. Takes multiple YouTube video URLs from text files
2. Downloads audio content from each URL using yt-dlp
3. Merges all audio files into a single track using FFmpeg
4. Creates a video file with custom background and character overlay
5. Outputs a final `.mp4` file

## Architecture

The project is designed as a **CLI-first tool** with the following core workflow:

- **CLI Interface**: `l2v` command and `run.py` script
- **Audio Processing**: yt-dlp for YouTube downloads, FFmpeg for audio/video manipulation
- **Visual Generation**: PIL/Pillow for custom background creation
- **Data Flow**: Text files → URL extraction → Audio download → Background generation → Video creation

### Key Functions
- `cli_main()`: Main CLI handler with wildcard support and --force option
- `process_single_file(text_name, force)`: Process individual text files
- `extract_urls_from_text(text_path)`: Extract YouTube URLs from text file
- `download_audio_from_urls(urls, output_dir)`: Download audio from YouTube URLs using yt-dlp
- `create_background_image(output_path, width, height)`: Generate custom backgrounds with character overlay
- `create_video_with_playlist(audio_files, output_video)`: Generate complete video from audio files

## Development Commands

The project uses modern Python tooling:
- **Python 3.9+** (specified in pyproject.toml)
- **uv**: Modern Python package manager
- **Package installation**: `uv sync` or `uv pip install -e .`
- **CLI execution**: `l2v filename.txt` or `python run.py filename.txt`
- **Package import**: `from src.links2video import ...`

## CLI Usage

### Basic Commands
```bash
# Process single file
l2v 2024.04.txt

# Process with force overwrite
l2v 2024.04.txt --force

# Process multiple files with wildcards
l2v "*"
l2v "*.txt"
l2v "2024*.txt" --force
```

### Input/Output Structure
- **Input files**: `inputs/filename.txt` (one YouTube URL per line)
- **Output videos**: `outputs/filename.mp4`
- **Asset files**: `assets/colors.txt` and `assets/character.png` for customization

## Background Customization

### Color Customization
Edit `assets/colors.txt` to customize background colors:
```
#FFDE00
#FF6C2B
#C355B4
...
```
- Each line should contain a hex color code
- Random color is selected for each video generation

### Character Customization
- Replace `assets/character.png` with your custom character image
- Character will be positioned at screen center (25% of screen height)
- Supports PNG with transparency

## Dependencies & External Tools

The project relies on:
- **FFmpeg**: For audio merging and video generation
- **yt-dlp**: For YouTube audio downloads
- **PIL/Pillow**: For custom background image generation

## File Structure

Modern Python CLI package layout:
```
links2video/
├── src/
│   └── links2video/
│       ├── __init__.py              # Package initialization
│       ├── main.py                  # CLI application with argument parsing
│       ├── url_parser.py            # YouTube URL parsing from text files
│       ├── url_downloader.py        # YouTube audio download with yt-dlp
│       ├── video_generator.py       # Video generation and audio merging
│       └── background_generator.py  # Custom background image creation
├── assets/
│   ├── colors.txt                   # Custom color palette
│   └── character.png                # Character overlay image
├── inputs/                          # Input text files (user-created)
├── outputs/                         # Output MP4 files (auto-generated)
├── run.py                           # Direct execution script
├── pyproject.toml                   # Project configuration and dependencies
├── README.md                        # User documentation
└── CLAUDE.md                        # Claude Code guidance
```

# important-instruction-reminders
Do what has been asked; nothing more, nothing less.
NEVER create files unless they're absolutely necessary for achieving your goal.
ALWAYS prefer editing an existing file to creating a new one.
NEVER proactively create documentation files (*.md) or README files. Only create documentation files if explicitly requested by the User.