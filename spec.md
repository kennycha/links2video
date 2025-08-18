# spec.md - Links2Video Generator

## Overview

When you input YouTube video URLs:

1. Download audio/video content from each URL
2. Merge the downloaded audio files into one
3. Concatenate them in order to create a single audio file
4. Render it as a single video file with a designated background image

Finally, a `.mp4` video is generated locally.

---

## Tech Stack

- **Backend Framework**: FastAPI (w/ uvicorn)
- **Language**: Python 3.11+
- **Audio/Video Processing**: FFmpeg, yt-dlp
- **HTTP Client**: requests
- **Process Management**: subprocess

---

## Main Execution Flow

```mermaid
flowchart TD
    A[User: Input YouTube URLs] --> B[FastAPI: Call /process]
    B --> C[Parse and validate YouTube URLs]
    C --> D[Download YouTube content with yt-dlp]
    D --> E[Merge mp3s into one with FFmpeg]
    E --> F[Generate mp4 from image + mp3 with FFmpeg]
    F --> G[Save output.mp4 and return result]
```

---

## API Specification

### POST /process

- **Description**: Execute video generation flow by receiving YouTube URLs
- **Request Body**:
  ```json
  {
    "urls": [
      "https://www.youtube.com/watch?v=abc123",
      "https://www.youtube.com/watch?v=def456"
    ],
    "prefer_official": true
  }
  ```
- **Response**:
  ```json
  {
    "status": "success",
    "output_video": "output_20250817_123456.mp4",
    "tracks": ["URL 1", "URL 2", "URL 3"],
    "message": "Video generated successfully. File size: 15.2MB"
  }
  ```

---

## Main Function Description

| Function Name                              | Description                                      |
| ------------------------------------------ | ------------------------------------------------ |
| `extract_urls_from_text(text_path)`        | Extract YouTube URLs from text file             |
| `download_audio_from_urls(urls, dir)`      | Download audio from YouTube URLs with yt-dlp    |
| `merge_audio_files(files, output)`         | Merge multiple audio files with FFmpeg          |
| `create_video_with_playlist(files, out)`   | Generate complete video from audio files        |

---

## Directory Structure (Expected)

```
links2video/
├── src/
│   └── links2video/
│       ├── main.py
│       ├── url_parser.py
│       ├── url_downloader.py
│       └── video_generator.py
├── inputs/
│   └── 2023.04.txt
├── outputs/
│   └── 2023.04.mp4
├── run.py
├── pyproject.toml
└── background.jpg  # Auto-generated
```

