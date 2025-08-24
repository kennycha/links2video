# Links2Video

Automated CLI tool for merging multiple YouTube links into a single video

## Features

- Extract audio from multiple YouTube URLs
- Merge multiple audio files into one
- Generate video with background image
- Support for wildcard patterns to process multiple files
- Skip existing files or force overwrite with `--force` option

## Quick Start

### 1. Install uv (if not already installed)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Install Dependencies

```bash
# Install package and dependencies
uv sync

# Or install in development mode
uv pip install -e .
```

### 3. Install External Tools

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

### 3. Prepare Input Files

Create a text file in the `inputs/` directory with YouTube URLs (one per line):

```
# inputs/2024.04.txt
https://www.youtube.com/watch?v=abc123
https://www.youtube.com/watch?v=def456
https://www.youtube.com/watch?v=ghi789
```

### 4. Run the Tool

```bash
# Method 1: Use the l2v command (recommended, after uv sync)
l2v 2024.04.txt

# Method 2: Use uv run with run.py
uv run python run.py 2024.04.txt

# Method 3: Run directly (if installed with uv pip install -e .)
python run.py 2024.04.txt
```

## CLI Usage

### Basic Usage

```bash
# Process a single file
l2v filename.txt

# Force overwrite existing output files
l2v filename.txt --force
```

### Wildcard Patterns

```bash
# Process all .txt files in inputs/ directory
l2v "*"

# Force overwrite for all files
l2v "*" --force
```

> **Note**: Use quotes around the asterisk to prevent shell expansion: `l2v "*"`

|

### Output

- Input files: `inputs/filename.txt`
- Output videos: `outputs/filename.mp4`
- Progress tracking with success/skip/failure counts

## Customization

### Background Colors

Edit `assets/colors.txt` to customize video background colors:

```
#FFDE00
#FF6C2B
#C355B4
#6E5BB1
...
```

- Each line should contain a hex color code
- A random color is selected for each video generation
- Add or remove colors as desired

### Character Overlay

Replace `assets/character.png` with your custom character image:

- **Position**: Centered on screen
- **Size**: 25% of screen height (about 270px on 1080p)
- **Format**: PNG with transparency support
- **Recommended**: 500x500px or similar square dimensions

## Project Structure

```
links2video/
├── src/
│   └── links2video/
│       ├── __init__.py              # Package initialization
│       ├── main.py                  # Main CLI application
│       ├── url_parser.py            # YouTube URL extraction from text files
│       ├── url_downloader.py        # YouTube audio download with yt-dlp
│       ├── video_generator.py       # Video generation and audio merging
│       └── background_generator.py  # Custom background image creation
├── assets/
│   ├── colors.txt                   # Custom color palette
│   └── character.png                # Character overlay image
├── inputs/                          # Input text files (create manually)
├── outputs/                         # Output MP4 files (generated automatically)
├── run.py                           # Direct execution script
└── pyproject.toml                   # Project configuration and dependencies
```

## Dependencies

- **yt-dlp**: YouTube audio download
- **FFmpeg**: Audio merging and video generation
- **requests**: HTTP requests
- **beautifulsoup4**: HTML parsing
- **paddlepaddle + paddleocr**: OCR capabilities

## Development

```bash
# Install in development mode with uv
uv sync --dev

# Run without installation using uv
uv run python run.py filename.txt

# Add new dependencies
uv add package-name

# Add development dependencies
uv add --dev package-name

# Create lock file
uv lock
```

## Important Notes

- Use YouTube downloads in compliance with copyright laws
- Recommended for personal use only
- Processing large files may take considerable time
- Requires stable internet connection for YouTube downloads
- FFmpeg must be installed and available in PATH
